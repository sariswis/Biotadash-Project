from sqlmodel import Field
from ..base_model import BaseSQLModel
from typing import Optional
from .enums import Enum_No_Value, Enum_Area_Type

class Dim_Location(BaseSQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)

    place: str = Field(default=Enum_No_Value.Unknown, max_length=50)
    region_of_country: str = Field(default=Enum_No_Value.Unknown, max_length=50)
    country: str = Field(max_length=30)
    area_type: Enum_Area_Type = Field(default=Enum_Area_Type.Unknown, max_length=50)
    latitude: float = Field()
    longitude: float = Field()
