from sqlmodel import select, and_
from persistence.database_config import get_session 
from entities.fact_tables.fact_selected_OTU import Fact_Selected_OTU

def save(selected_OTU: Fact_Selected_OTU, use_bulk_engine: bool = False) -> None:
    """
    Save a selected OTU record to the database.
    """
    with get_session(use_bulk_engine) as session:
        session.add(selected_OTU)
        session.commit()

def save_all(selected_OTUs: list[Fact_Selected_OTU], use_bulk_engine: bool = False) -> None:
    """
    Save multiple selected OTU records to the database.
    """
    with get_session(use_bulk_engine) as session:
        session.add_all(selected_OTUs)
        session.commit()

def find_microorganism_id_by_otu_id_and_study_id(otu_id: int, study_id: int, use_bulk_engine: bool = False) -> int:
    """
    Find the microorganism ID by OTU ID and study ID.
    Returns the microorganism ID if found.
    """
    with get_session(use_bulk_engine) as session:
        statement = (
            select(Fact_Selected_OTU.microorganism_id)
            .where(
                and_(
                    Fact_Selected_OTU.otu_id == otu_id,
                    Fact_Selected_OTU.study_id == study_id
                )
            )
            .limit(1)
        )
        return session.exec(statement).one()