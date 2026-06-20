from sqlmodel import select
from persistence.database_config import get_session 
from entities.dimensions.dim_study import Dim_Study

def save(study: Dim_Study, use_bulk_engine: bool = False) -> None:
    """
    Save a study to the database.
    """
    with get_session(use_bulk_engine) as session:
        session.add(study)
        session.commit()

def save_all(studies: list[Dim_Study], use_bulk_engine: bool = False) -> None:
    """
    Save multiple studies to the database.
    """
    with get_session(use_bulk_engine) as session:
        session.add_all(studies)
        session.commit()

def find_by_id(id: int) -> Dim_Study | None:
    """
    Find a study by its ID.
    Returns the study if found, otherwise None.
    """
    with get_session() as session:
        statement = (
            select(
                Dim_Study
            ).where(
                Dim_Study.id == id
            ).limit(1)
        )
        return session.exec(statement).one_or_none()
    
def find_all() -> list[Dim_Study]:
    """
    Find all studies in the database.
    """
    with get_session() as session:
        statement = select(Dim_Study)
        return session.exec(statement).all()

def find_id_first_study(use_bulk_engine: bool = False) -> int:
    """
    Find the ID of the first study in the database.
    """
    with get_session(use_bulk_engine) as session:
        return session.exec(select(Dim_Study.id).limit(1)).one()

def find_start_date_id_by_id(id: int, use_bulk_engine: bool = False) -> int:
    """
    Find the start date ID of a study by its ID.
    """
    with get_session(use_bulk_engine) as session:
        statement = (
            select(
                Dim_Study.start_date_id
            ).where(
                Dim_Study.id == id
            ).limit(1)
        )
        return session.exec(statement).one()