from sqlmodel import select, func
from persistence.database_config import get_session 
from entities.dimensions.dim_user import Dim_User
from entities.dimensions.enums import Enum_User_Role

def save(user: Dim_User, use_bulk_engine: bool = False) -> None:
    """
    Save a user to the database.
    """
    with get_session(use_bulk_engine) as session:
        session.add(user)
        session.commit()

def save_all(users: list[Dim_User], use_bulk_engine: bool = False) -> None:
    """
    Save multiple users to the database.
    """
    with get_session(use_bulk_engine) as session:
        session.add_all(users)
        session.commit()

def find_by_id(id: int) -> Dim_User | None:
    """
    Find a user by its ID.
    Returns the user if found, otherwise None.
    """
    with get_session() as session:
        statement = (
            select(
                Dim_User.id,
                Dim_User.username,
            ).where(
                Dim_User.id == id
            ).limit(1)
        )
        return session.exec(statement).one_or_none()
    
def count_users() -> int:
    """
    Count the total number of users in the database.
    """
    with get_session() as session:
        statement = select(func.count()).select_from(Dim_User)
        result = session.exec(statement).one()
        return result
    
def find_by_username(username: str) -> Dim_User | None:
    """
    Find a user by their username.
    Returns the user if found, otherwise None.
    """
    with get_session() as session:
        statement = (
            select(
                Dim_User
            ).where(
                Dim_User.username == username
            ).limit(1)
        )

        return session.exec(statement).one_or_none()
    
def find_all() -> list[Dim_User]:
    """
    Find all users in the database.
    """
    with get_session() as session:
        statement = select(Dim_User)
        return session.exec(statement).all()
    
def get_all_available_roles() -> list[str]:
    """
    Get all available user roles from the enumeration.
    """
    return [role.value for role in Enum_User_Role]
