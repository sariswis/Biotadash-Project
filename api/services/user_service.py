from argon2 import PasswordHasher, exceptions as argon2_exceptions

from repositories.dimensions import dim_user_repository
from entities.dimensions.dim_user import Dim_User

ph = PasswordHasher()

def create_user(username: str, role: str, password: str) -> Dim_User:
    """
    Create a new user in the database.
    This function checks if the username already exists and raises an error if it does.
    The password is automatically hashed before saving the user.
    """
    foundUser = dim_user_repository.find_by_username(username)
    
    if not username or not role or not password:
        raise ValueError("Username, role, and password are required")
    
    if foundUser:
        raise ValueError("Username already exists")
    
    user = Dim_User(
        username = username, 
        role = role,
        password_hash = password
    )
    
    dim_user_repository.save(user)
    return user

def find_by_username(username: str) -> Dim_User | None:
    """
    Find a user by username.
    Returns the user if found, otherwise returns None.
    """
    return dim_user_repository.find_by_username(username)

def count_users() -> int:
    """
    Count the total number of users in the database.
    """
    return dim_user_repository.count_users()

def authenticate_user(username: str, password: str) -> Dim_User | None:
    """
    Authenticate a user by username and password.
    """
    user = dim_user_repository.find_by_username(username)
    if not user:
        return None
    try:
        ph.verify(user.password_hash, password)
        return user
    except argon2_exceptions.VerifyMismatchError:
        return None

def get_all_available_roles() -> list[str]:
    """
    Get all available user roles.
    """
    return dim_user_repository.get_all_available_roles()