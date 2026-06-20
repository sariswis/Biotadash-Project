from enum import Enum, auto

class Enum_User_Role(str, Enum):
    Admin = "Admin"
    User = "User"

class Enum_No_Value(str, Enum):
    Unknown = "Unknown"

class Enum_Yes_No(str, Enum):
    Yes = "Yes"
    No = "No"
    Unknown = "Unknown"

class Enum_Socioeconomic_Status(str, Enum):
    Low = "Low"
    Medium = "Medium"
    High = "High"
    Unknown = "Unknown"

class Enum_Area_Type(str, Enum):
    Urban = "Urban"
    Rural = "Rural"
    Other = "Other"
    Unknown = "Unknown"

class Enum_Sex(str, Enum):
    Male = "Male"
    Female = "Female"
    Other = "Other"
    Unknown = "Unknown"

class Enum_BMI_Category(str, Enum):
    Underweight = "Underweight"
    Normoweight = "Normoweight"
    Overweight = "Overweight"
    Obese = "Obese"
    Unknown = "Unknown"

class Enum_Cardiometabolic_Status(str, Enum):
    Healthy = "Healthy"
    Abnormal = "Abnormal"
    Unknown = "Unknown"

class Enum_Stool_Consistency(str, Enum):
    Mushy = "Mushy"
    Normal = "Normal"
    Hard = "Hard"
    Diarrheic = "Diarrheic"
    Unknown = "Unknown"

class Enum_Month_Name(str, Enum):
    January = auto()
    February = auto()
    March = auto()
    April = auto()
    May = auto()
    June = auto()
    July = auto()
    August = auto()
    September = auto()
    October = auto()
    November = auto()
    December = auto()