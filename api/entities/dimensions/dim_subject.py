from sqlmodel import Field
from ..base_model import BaseSQLModel
from typing import Optional
from .enums import Enum_No_Value, Enum_Socioeconomic_Status, Enum_Sex

class Dim_Subject(BaseSQLModel, table=True):
    id: Optional[int] = Field(primary_key=True)
    place_of_origin_id: int = Field(foreign_key="dim_location.id")

    id_from_study: str = Field(max_length=50)
    age: int = Field(ge=0, le=150)
    age_range: str = Field(max_length=10)
    general_age_range: str = Field(max_length=10)
    sex: Enum_Sex = Field(max_length=15)
    socioeconomic_status: Enum_Socioeconomic_Status = Field(default=Enum_Socioeconomic_Status.Unknown, max_length=50)
    specific_socioeconomic_status: Optional[int] = Field(default=None, ge=0)
    ethnicity: str = Field(default=Enum_No_Value.Unknown, max_length=50)