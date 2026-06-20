from persistence.database_config import get_session 
from entities.fact_tables.fact_present_OTU import Fact_Present_OTU

def save(present_OTU: Fact_Present_OTU, use_bulk_engine: bool = False) -> None:
    """
    Save a present OTU record to the database.
    """
    with get_session(use_bulk_engine) as session:
        session.add(present_OTU)
        session.commit()

def save_all(present_OTUs: list[Fact_Present_OTU], use_bulk_engine: bool = False) -> None:
    """
    Save multiple present OTU records to the database.
    """
    with get_session(use_bulk_engine) as session:
        session.add_all(present_OTUs)
        session.commit()