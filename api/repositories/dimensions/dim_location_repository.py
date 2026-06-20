from sqlmodel import select
from persistence.database_config import get_session 
from entities.dimensions.dim_location import Dim_Location

def save(location: Dim_Location, use_bulk_engine: bool = False) -> None:
    """
    Save a location to the database.
    """
    with get_session(use_bulk_engine) as session:
        session.add(location)
        session.commit()

def save_all(locations: list[Dim_Location], use_bulk_engine: bool = False) -> None:
    """
    Save multiple locations to the database.
    """
    with get_session(use_bulk_engine) as session:
        session.add_all(locations)
        session.commit()

def find_by_id(id: int) -> Dim_Location | None:
    """
    Find a location by its ID.
    Returns the location if found, otherwise None.
    """
    with get_session() as session:
        statement = (
            select(
                Dim_Location
            ).where(
                Dim_Location.id == id
            ).limit(1)
        )
        return session.exec(statement).one_or_none()
    
def find_all() -> list[Dim_Location]:
    """
    Find all locations in the database.
    """
    with get_session() as session:
        statement = select(Dim_Location)
        return session.exec(statement).all()

def find_id_by_place(place: str, use_bulk_engine: bool = False) -> int:
    """
    Find the ID of a location based on its place.
    """
    with get_session(use_bulk_engine) as session:
        statement = (
            select(
                Dim_Location.id
            ).where(
                Dim_Location.place == place
            ).limit(1)
        )
        return session.exec(statement).one()
    
    