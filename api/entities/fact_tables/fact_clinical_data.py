from sqlmodel import Field
from ..base_model import BaseSQLModel
from typing import Optional

class Fact_Clinical_Data(BaseSQLModel, table=True):
    subject_id: int = Field(foreign_key="dim_subject.id", primary_key=True)
    clinical_category_id: int = Field(foreign_key="dim_clinical_category.id", primary_key=True)
    date_id: int = Field(foreign_key="dim_date.id", primary_key=True)

    BMI: Optional[float] = Field(default=None)
    body_fat_percentage: Optional[float] = Field(default=None)
    waist_circumference: Optional[float] = Field(default=None)
    total_cholesterol: Optional[float] = Field(default=None)
    HDL: Optional[float] = Field(default=None)
    LDL: Optional[float] = Field(default=None)
    VLDL: Optional[float] = Field(default=None)
    triglycerides: Optional[float] = Field(default=None)
    adiponectin: Optional[float] = Field(default=None)
    glucose: Optional[float] = Field(default=None)
    insulin: Optional[float] = Field(default=None)
    HbA1c: Optional[float] = Field(default=None)
    HOMA_IR: Optional[float] = Field(default=None)
    hs_CRP: Optional[float] = Field(default=None)
    systolic_blood_pressure: Optional[int] = Field(default=None)
    diastolic_blood_pressure: Optional[int] = Field(default=None)
    MET_min_week: Optional[float] = Field(default=None)
