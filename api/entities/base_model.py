from sqlmodel import SQLModel

class BaseSQLModel(SQLModel):
    def __init__(self, **kwargs):
        self.Config.table = False
        super().__init__(**kwargs)
        self.Config.table = True

    class Config:
        validate_assignment = True