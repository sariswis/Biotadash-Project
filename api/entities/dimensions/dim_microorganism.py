from sqlmodel import Field
from ..base_model import BaseSQLModel
from typing import Optional
from .enums import Enum_No_Value

class Dim_Microorganism(BaseSQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    
    kingdom: str = Field(max_length=30)
    phylum: str = Field(max_length=30)
    class_: str = Field(alias="class", default=Enum_No_Value.Unknown, max_length=30)  # "class" is a reserved word in Python
    order: str = Field(default=Enum_No_Value.Unknown, max_length=30)
    family: str = Field(default=Enum_No_Value.Unknown, max_length=30)
    genus: str = Field(default=Enum_No_Value.Unknown, max_length=30)
    species: str = Field(default=Enum_No_Value.Unknown, max_length=30)
