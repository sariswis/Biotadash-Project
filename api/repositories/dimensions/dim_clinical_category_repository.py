from sqlmodel import select, and_
from persistence.database_config import get_session 
from entities.dimensions.dim_clinical_category import Dim_Clinical_Category

def save(clinical_category: Dim_Clinical_Category, use_bulk_engine: bool = False) -> None:
    """
    Save a clinical category to the database.
    """
    with get_session() as session:
        session.add(clinical_category)
        session.commit()

def save_all(clinical_categories: list[Dim_Clinical_Category], use_bulk_engine: bool = False) -> None:
    """
    Save multiple clinical categories to the database.
    """
    with get_session(use_bulk_engine) as session:
        session.add_all(clinical_categories)
        session.commit()

def find_by_id(id: int) -> Dim_Clinical_Category | None:
    """
    Find a clinical category by its ID.
    Returns the clinical category if found, otherwise None.
    """
    with get_session() as session:
        statement = (
            select(
                Dim_Clinical_Category
            ).where(
                Dim_Clinical_Category.id == id
            ).limit(1)
        )
        return session.exec(statement).one_or_none()

def find_all() -> list[Dim_Clinical_Category]:
    """
    Find all clinical categories in the database.
    """
    with get_session() as session:
        statement = select(Dim_Clinical_Category)
        return session.exec(statement).all()

def find_id_by_attributes(
        BMI_category: str, 
        cardiometabolic_status: str, 
        is_smoker: str, 
        takes_medicine: str, 
        stool_consistency: str, 
        has_fecal_occult_blood: str,
        use_bulk_engine: bool = False
    ) -> int:
    """
    Find the ID of a clinical category based on its attributes.
    """
    with get_session(use_bulk_engine) as session:
        statement = (
            select(
                Dim_Clinical_Category.id
            ).where(
                and_(
                    Dim_Clinical_Category.BMI_category == BMI_category,
                    Dim_Clinical_Category.cardiometabolic_status == cardiometabolic_status,
                    Dim_Clinical_Category.is_smoker == is_smoker,
                    Dim_Clinical_Category.takes_medicine == takes_medicine,
                    Dim_Clinical_Category.stool_consistency == stool_consistency,
                    Dim_Clinical_Category.has_fecal_occult_blood == has_fecal_occult_blood
                )
            ).limit(1)
        )
        return session.exec(statement).one()