from sqlmodel import Field
from ..base_model import BaseSQLModel
from typing import Optional
from argon2 import PasswordHasher
from .enums import Enum_User_Role

class Dim_User(BaseSQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    username: str = Field(max_length=50)
    password_hash: str = Field(max_length=256)
    role: Enum_User_Role = Field(default=Enum_User_Role.User)

    def __init__(self, **data):
        """
        Initialize the user model with optional password hashing.
        If a password is provided, it will be hashed before storing.
        """
        if "password_hash" in data:
            ph = PasswordHasher()
            data["password_hash"] = ph.hash(data["password_hash"])
        
        super().__init__(**data)
