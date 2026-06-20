from sqlmodel import Field
from ..base_model import BaseSQLModel

class Fact_Beta_Diversity_Registry(BaseSQLModel, table=True):
    study_id: int = Field(foreign_key="dim_study.id", primary_key=True)
    subject_1_id: int = Field(foreign_key="dim_subject.id", primary_key=True)
    subject_2_id: int = Field(foreign_key="dim_subject.id", primary_key=True)
    date_id: int = Field(foreign_key="dim_date.id", default=10000101)

    weighted_unifrac: float = Field(ge=0)
    unweighted_unifrac: float = Field(ge=0)