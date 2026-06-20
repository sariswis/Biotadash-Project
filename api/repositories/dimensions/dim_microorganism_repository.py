from sqlmodel import select, and_
from persistence.database_config import get_session 
from entities.dimensions.dim_microorganism import Dim_Microorganism

def save(microorganism: Dim_Microorganism, use_bulk_engine: bool = False) -> None:
    """
    Save a microorganism to the database.
    """
    with get_session(use_bulk_engine) as session:
        session.add(microorganism)
        session.commit()

def save_all(microorganisms: list[Dim_Microorganism], use_bulk_engine: bool = False) -> None:
    """
    Save multiple microorganisms to the database.
    """
    with get_session(use_bulk_engine) as session:
        session.add_all(microorganisms)
        session.commit()

def has_attribute(attribute: str) -> bool:
    """
    Check if the Dim_Microorganism class has a specific attribute.
    """
    return hasattr(Dim_Microorganism, attribute)

def find_by_id(id: int) -> Dim_Microorganism | None:
    """
    Find a microorganism by its ID.
    Returns the microorganism if found, otherwise None.
    """
    with get_session() as session:
        statement = (
            select(
                Dim_Microorganism
            ).where(
                Dim_Microorganism.id == id
            ).limit(1)
        )
        return session.exec(statement).one_or_none()
    
def find_all() -> list[Dim_Microorganism]:
    """
    Find all microorganisms in the database.
    """
    with get_session() as session:
        statement = select(Dim_Microorganism)
        return session.exec(statement).all()

def find_id_by_attributes(
        kingdom: str,
        phylum: str,
        class_: str,
        order: str,
        family: str,
        genus: str,
        species: str,
        use_bulk_engine: bool = False
    ) -> int:
    """
    Find the ID of a microorganism based on its taxonomic attributes.
    """
    with get_session(use_bulk_engine) as session:
        statement = (
            select(
                Dim_Microorganism.id
            ).where(
                and_(
                    Dim_Microorganism.kingdom == kingdom,
                    Dim_Microorganism.phylum == phylum,
                    Dim_Microorganism.class_ == class_,
                    Dim_Microorganism.order == order,
                    Dim_Microorganism.family == family,
                    Dim_Microorganism.genus == genus,
                    Dim_Microorganism.species == species
                )
            ).limit(1)
        )
        return session.exec(statement).first()