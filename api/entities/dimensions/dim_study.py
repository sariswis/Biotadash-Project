from sqlmodel import Field
from ..base_model import BaseSQLModel
from typing import Optional

class Dim_Study(BaseSQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    start_date_id: int = Field(foreign_key="dim_date.id")
    finish_date_id: int = Field(foreign_key="dim_date.id")
    user_id: int = Field(foreign_key="dim_user.id")

    name: str = Field(max_length=50)
    description: Optional[str] = Field(default=None, max_length=256)
