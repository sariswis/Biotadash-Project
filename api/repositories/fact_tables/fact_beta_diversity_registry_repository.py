from persistence.database_config import get_session 
from entities.fact_tables.fact_beta_diversity_registry import Fact_Beta_Diversity_Registry

def save(beta_diversity: Fact_Beta_Diversity_Registry, use_bulk_engine: bool = False) -> None:
    """
    Save a beta diversity record to the database.
    """
    with get_session(use_bulk_engine) as session:
        session.add(beta_diversity)
        session.commit()

def save_all(beta_diversities: list[Fact_Beta_Diversity_Registry], use_bulk_engine: bool = False) -> None:
    """
    Save multiple beta diversity records to the database.
    """
    with get_session(use_bulk_engine) as session:
        session.add_all(beta_diversities)
        session.commit()