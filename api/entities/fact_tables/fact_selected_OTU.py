from sqlmodel import Field
from ..base_model import BaseSQLModel

class Fact_Selected_OTU(BaseSQLModel, table=True):
    microorganism_id: int = Field(foreign_key="dim_microorganism.id", primary_key=True)
    study_id: int = Field(foreign_key="dim_study.id", primary_key=True)

    otu_id: str = Field(max_length=50, primary_key=True)
    size: int = Field(ge=0)
