from sqlmodel import Field, SQLModel
from .enums import Enum_Month_Name

class Dim_Date(SQLModel, table=True):
    id: int = Field(primary_key=True)
    
    day: int = Field(ge=1, le=31)
    month: int = Field(ge=1, le=12)
    year: int = Field(ge=1000, le=3000)
    month_name: Enum_Month_Name = Field()

    def __init__(self, **data):
        """
        Set id and month_name based on available information during model creation.
        """
        # Generate the ID as YYYYMMDD format
        if "year" in data and "month" in data and "day" in data:
            data["id"] = data["year"] * 10000 + data["month"] * 100 + data["day"]
        
        # Set month_name based on month value
        if "month" in data:
            for month_enum in Enum_Month_Name:
                if int(month_enum.value) == data["month"]:
                    data["month_name"] = month_enum.name
                    break
        
        super().__init__(**data)
