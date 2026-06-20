from sqlmodel import Field
from ..base_model import BaseSQLModel
from typing import Optional

class Fact_Study_Enrollment(BaseSQLModel, table=True):
    subject_id: int = Field(foreign_key="dim_subject.id", primary_key=True)
    study_id: int = Field(foreign_key="dim_study.id", primary_key=True)
    date_id: int = Field(foreign_key="dim_date.id", default=10000101)

    richness: Optional[int] = Field(ge=0, default=None)
    shannon_index: Optional[float] = Field(ge=0, default=None)
    simpson_index: Optional[float] = Field(ge=0, le=1, default=None)