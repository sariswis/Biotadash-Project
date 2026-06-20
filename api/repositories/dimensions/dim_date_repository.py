from sqlmodel import select
from persistence.database_config import get_session 
from entities.dimensions.dim_date import Dim_Date

def save(date: Dim_Date, use_bulk_engine: bool = False) -> None:
    """
    Save a date to the database.
    """
    with get_session(use_bulk_engine) as session:
        session.add(date)
        session.commit()

def save_all(dates: list[Dim_Date], use_bulk_engine: bool = False) -> None:
    """
    Save multiple dates to the database.
    """
    with get_session(use_bulk_engine) as session:
        session.add_all(dates)
        session.commit()

def find_by_id(id: int) -> Dim_Date | None:
    """
    Find a date by its ID.
    Returns the date if found, otherwise None.
    """
    with get_session() as session:
        statement = (
            select(
                Dim_Date
            ).where(
                Dim_Date.id == id
            ).limit(1)
        )
        return session.exec(statement).one_or_none()
    
def find_all() -> list[Dim_Date]:
    """
    Find all dates in the database.
    """
    with get_session() as session:
        statement = select(Dim_Date)
        return session.exec(statement).all()