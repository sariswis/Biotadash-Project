from sqlmodel import select, func, literal

from persistence.database_config import get_session 

from entities.dimensions.dim_clinical_category import Dim_Clinical_Category
from entities.dimensions.dim_location import Dim_Location
from entities.dimensions.dim_subject import Dim_Subject

from entities.fact_tables.fact_clinical_data import Fact_Clinical_Data
from entities.fact_tables.fact_study_enrollment import Fact_Study_Enrollment
    
def get_map_locations() -> list[tuple[str, float, float, int]]:
    """
    Fetches locations with their coordinates and the number of subjects from the database.
    Returns a list of tuples containing place, latitude, longitude, and number of subjects.
    """
    with get_session() as session:
        statement = (
            select(
                Dim_Location.place,
                Dim_Location.latitude,
                Dim_Location.longitude,
                func.count(Dim_Subject.id).label("num_subjects")
            ).join(
                Dim_Subject, Dim_Location.id == Dim_Subject.place_of_origin_id
            ).group_by(
                Dim_Location.place, Dim_Location.latitude, Dim_Location.longitude
            )
        )
        return session.exec(statement).all()
    
def get_population_pyramid() -> list[tuple[str, str, int]]:
    """
    Fetches the population pyramid data from the database.
    Returns a list of tuples containing age range, sex, and count.
    """
    with get_session() as session:
        statement = (
            select(Dim_Subject.age_range, Dim_Subject.sex, func.count())
            .group_by(Dim_Subject.age_range, Dim_Subject.sex)
            .order_by(Dim_Subject.age_range)
        )
        return session.exec(statement).all()
    
def get_grouped_categorical_variable_counts(variable: str) -> list[tuple[str, int]]:
    """
    Fetches counts of a categorical variable grouped by its values.
    The variable should be a column name from one of the known dimension tables.
    """
    with get_session() as session:
        if hasattr(Dim_Subject, variable):
            column = getattr(Dim_Subject, variable)
            statement = (
                select(column, func.count())
                .group_by(column)
                .order_by(column)
            )
        elif hasattr(Dim_Location, variable):
            column = getattr(Dim_Location, variable)
            statement = (
                select(column, func.count())
                .join(Dim_Subject, Dim_Subject.place_of_origin_id == Dim_Location.id)
                .group_by(column)
                .order_by(column)
            )
        elif hasattr(Dim_Clinical_Category, variable):
            column = getattr(Dim_Clinical_Category, variable)
            statement = (
                select(column, func.count())
                .join(Fact_Clinical_Data, Fact_Clinical_Data.clinical_category_id == Dim_Clinical_Category.id)
                .group_by(column)
                .order_by(column)
            )
        else:
            raise ValueError(f"Variable {variable} not found in known dimension tables.")
        
        return session.exec(statement).all()

def get_categorical_variable(variable: str) -> list[str]:
    """
    Fetches categorical variables values from the database.
    The variable should be a column name from one of the known dimension tables.
    """
    with get_session() as session:
        if hasattr(Dim_Subject, variable):
            column = getattr(Dim_Subject, variable)
            statement = select(column).order_by(column)
        elif hasattr(Dim_Location, variable):
            column = getattr(Dim_Location, variable)
            statement = (
                select(column)
                .join(Dim_Subject, Dim_Subject.place_of_origin_id == Dim_Location.id)
                .order_by(column)
            )
        elif hasattr(Dim_Clinical_Category, variable):
            column = getattr(Dim_Clinical_Category, variable)
            statement = (
                select(column)
                .join(Fact_Clinical_Data, Fact_Clinical_Data.clinical_category_id == Dim_Clinical_Category.id)
                .order_by(column)
            )
        else:
            raise ValueError(f"Variable {variable} not found in known dimension tables.")
        
        return session.exec(statement).all()
    
def get_categorical_variable_by_subject_ids(variable: str, subject_ids: list[int]) -> list[str]:
    """
    Fetches categorical variables values from the database for specific subject IDs.
    The variable should be a column name from one of the known dimension tables.
    """
    with get_session() as session:
        if variable == "overall":
            statement = (
                select(
                    Dim_Subject.id,
                    literal(variable),
                )
                .where(Dim_Subject.id.in_(subject_ids))
                .order_by(Dim_Subject.id)
            )
            return session.exec(statement).all()
        if hasattr(Dim_Subject, variable):
            column = getattr(Dim_Subject, variable)
            statement = (
                select(
                    Dim_Subject.id,
                    column
                )
                .where(Dim_Subject.id.in_(subject_ids))
                .order_by(Dim_Subject.id)
            )
        elif hasattr(Dim_Location, variable):
            column = getattr(Dim_Location, variable)
            statement = (
                select(
                    Dim_Subject.id,
                    column
                )
                .join(Dim_Subject, Dim_Subject.place_of_origin_id == Dim_Location.id)
                .where(Dim_Subject.id.in_(subject_ids))
                .order_by(Dim_Subject.id)
            )
        elif hasattr(Dim_Clinical_Category, variable):
            column = getattr(Dim_Clinical_Category, variable)
            statement = (
                select(
                    Fact_Clinical_Data.subject_id,
                    column
                )
                .join(Fact_Clinical_Data, Fact_Clinical_Data.clinical_category_id == Dim_Clinical_Category.id)
                .where(Fact_Clinical_Data.subject_id.in_(subject_ids))
                .order_by(Fact_Clinical_Data.subject_id)
            )
        else:
            raise ValueError(f"Variable {variable} not found in known dimension tables.")
        
        return session.exec(statement).all()

def get_numeric_variable(variable: str) -> list[float]:
    """
    Fetches numeric variables values from the database.
    The variable should be a column name from one of the known fact or dimension tables.
    """
    with get_session() as session:
        if hasattr(Dim_Subject, variable):
            statement = select(getattr(Dim_Subject, variable))
        elif hasattr(Fact_Clinical_Data, variable):
            statement = select(getattr(Fact_Clinical_Data, variable))
        elif hasattr(Fact_Study_Enrollment, variable):
            statement = select(getattr(Fact_Study_Enrollment, variable))
        else:
            raise ValueError(f"Numeric variable {variable} not found in known fact or dimension tables.")
        return session.exec(statement).all()