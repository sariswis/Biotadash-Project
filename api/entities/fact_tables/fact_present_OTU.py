from sqlmodel import Field
from ..base_model import BaseSQLModel

class Fact_Present_OTU(BaseSQLModel, table=True):
    microorganism_id: int = Field(foreign_key="dim_microorganism.id", primary_key=True)
    subject_id: int = Field(foreign_key="dim_subject.id", primary_key=True)
    study_id: int = Field(foreign_key="dim_study.id", primary_key=True)

    otu_id: str = Field(max_length=50, primary_key=True)
    abundance: int = Field(gt=0)
