from sqlmodel import select
from persistence.database_config import get_session 

def get_db_health_check() -> int:
    """
    Perform a health check on the database.
    """
    with get_session() as session:
        return session.exec(select(1)).first()