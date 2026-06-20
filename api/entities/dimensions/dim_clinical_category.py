from sqlmodel import Field
from ..base_model import BaseSQLModel
from typing import Optional
from .enums import Enum_BMI_Category, Enum_Cardiometabolic_Status, Enum_Yes_No, Enum_Stool_Consistency

class Dim_Clinical_Category(BaseSQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    
    BMI_category: Enum_BMI_Category = Field(default=Enum_BMI_Category.Unknown, max_length=50)
    cardiometabolic_status: Enum_Cardiometabolic_Status = Field(max_length=50)
    is_smoker: Enum_Yes_No = Field(default=Enum_Yes_No.Unknown, max_length=10)
    takes_medicine: Enum_Yes_No = Field(default=Enum_Yes_No.Unknown, max_length=10)
    stool_consistency: Enum_Stool_Consistency = Field(default=Enum_Stool_Consistency.Unknown, max_length=50)
    has_fecal_occult_blood: Enum_Yes_No = Field(default=Enum_Yes_No.Unknown, max_length=10)