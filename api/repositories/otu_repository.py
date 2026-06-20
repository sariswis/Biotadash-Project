from sqlmodel import select, func, text, literal
from persistence.database_config import get_session 

from entities.dimensions.dim_microorganism import Dim_Microorganism
from entities.dimensions.dim_clinical_category import Dim_Clinical_Category
from entities.dimensions.dim_location import Dim_Location
from entities.dimensions.dim_subject import Dim_Subject

from entities.fact_tables.fact_study_enrollment import Fact_Study_Enrollment
from entities.fact_tables.fact_selected_OTU import Fact_Selected_OTU
from entities.fact_tables.fact_clinical_data import Fact_Clinical_Data
from entities.fact_tables.fact_study_enrollment import Fact_Study_Enrollment
from entities.fact_tables.fact_beta_diversity_registry import Fact_Beta_Diversity_Registry

def get_alpha_diversity_metric_by_variable(metric: str, variable: str) -> list[tuple[str, float]]:
    """
    Fetches alpha diversity metrics grouped by a specified variable.
    The variable should be a column name from one of the known dimension tables.
    """
    with get_session() as session:
        metric_column = getattr(Fact_Study_Enrollment, metric)
        if variable == "overall":
            statement = (
                select(
                    literal(variable).label("group_value"),
                    metric_column,
                )
            )

        if hasattr(Dim_Subject, variable):
            column = getattr(Dim_Subject, variable).label("group_value")
            statement = (
                select(
                    column,
                    metric_column,
                )
                .join(Dim_Subject, Dim_Subject.id == Fact_Study_Enrollment.subject_id)
                .order_by(column)
            )

        elif hasattr(Dim_Location, variable):
            column = getattr(Dim_Location, variable).label("group_value")
            statement = (
                select(
                    column,
                    metric_column,
                )
                .join(Dim_Subject, Dim_Subject.id == Fact_Study_Enrollment.subject_id)
                .join(Dim_Location, Dim_Location.id == Dim_Subject.place_of_origin_id)
                .order_by(column)
            )
        
        elif hasattr(Dim_Clinical_Category, variable):
            column = getattr(Dim_Clinical_Category, variable).label("group_value")
            statement = (
                select(
                    column,
                    metric_column,
                )
                .join(Dim_Subject, Dim_Subject.id == Fact_Study_Enrollment.subject_id)
                .join(Fact_Clinical_Data, Fact_Clinical_Data.subject_id == Dim_Subject.id)
                .join(Dim_Clinical_Category, Dim_Clinical_Category.id == Fact_Clinical_Data.clinical_category_id)
                .order_by(column)
            )

        return session.exec(statement).all()
    
def get_taxonomic_rank_top_counts(rank_field: str, top_n: int) -> list[tuple[str, float]]:
    """
    Returns `top_n` taxonomy ranks and their percentages,
    plus 'others' if there are more.
    """
    with get_session() as session:
        rank_column = getattr(Dim_Microorganism, rank_field)

        # Subquery scalar for total counts
        total_subq = (
            select(func.sum(Fact_Selected_OTU.size))
            .scalar_subquery()
        )

        # CTE: top N counts
        top_cte = (
            select(
                rank_column.label("rank_value"),
                func.sum(Fact_Selected_OTU.size).label("count")
            )
            .select_from(Fact_Selected_OTU)
            .join(Dim_Microorganism, Fact_Selected_OTU.microorganism_id == Dim_Microorganism.id)
            .group_by(rank_column)
            .order_by(text("count DESC"))
            .limit(top_n)
            .cte("top_ranks")
        )

        # Main top_n with percentages
        total_cte = (
            select(func.sum(Fact_Selected_OTU.size).label("total_count"))
            .cte("total")
        )

        top_query = (
            select(
                top_cte.c.rank_value,
                (top_cte.c.count / total_cte.c.total_count * 100).label("percentage")
            )
            .select_from(top_cte)
            .join(total_cte, literal(True))  # Cross join
        )

        # "Others" category
        others_query = (
            select(
                literal("others").label("rank_value"),
                (func.sum(Fact_Selected_OTU.size) / total_subq * 100).label("percentage")
            )
            .select_from(Fact_Selected_OTU)
            .join(Dim_Microorganism, Fact_Selected_OTU.microorganism_id == Dim_Microorganism.id)
            .where(~rank_column.in_(select(top_cte.c.rank_value)))
        )

        final_query = top_query.union_all(others_query).order_by(text("percentage DESC"))

        return session.exec(final_query).all()

def get_beta_diversities(study_id: int, beta_diversity_variable: str) -> list[tuple[int, int, float]]:
    """
    Fetches beta diversity metrics for a specific study and beta diversity variable.
    """
    with get_session() as session:
        beta_diversity_column = getattr(Fact_Beta_Diversity_Registry, beta_diversity_variable)
        statement = (
            select(
                Fact_Beta_Diversity_Registry.subject_1_id,
                Fact_Beta_Diversity_Registry.subject_2_id,
                beta_diversity_column,
            )
            .where(
                Fact_Beta_Diversity_Registry.study_id == study_id
            )
            .order_by(
                Fact_Beta_Diversity_Registry.subject_1_id,
                Fact_Beta_Diversity_Registry.subject_2_id
            )
        )
    return session.exec(statement).all() 