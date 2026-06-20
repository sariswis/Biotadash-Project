from persistence.database_config import get_session 
from entities.fact_tables.fact_clinical_data import Fact_Clinical_Data

def save(clinical_data: Fact_Clinical_Data, use_bulk_engine: bool = False) -> None:
    """
    Save clinical data to the database.
    """
    with get_session(use_bulk_engine) as session:
        session.add(clinical_data)
        session.commit()

def save_all(clinical_data: list[Fact_Clinical_Data], use_bulk_engine: bool = False) -> None:
    """
    Save multiple clinical data records to the database.
    """
    with get_session(use_bulk_engine) as session:
        session.add_all(clinical_data)
        session.commit()