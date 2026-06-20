# Globals (loaded once at startup)
VARIABLES = None
    
# Initialize functions
def load_variables() -> None:
    """
    Load the available variables that can be queried from the database.
    It is divided in different categories and subcategories.
    It should be called once at application startup.
    """
    global VARIABLES
    VARIABLES = {
        "categorical": {
            "demographics": [
                "sex",
                "place",
                "general_age_range",
                "socioeconomic_status", 
                "specific_socioeconomic_status",
                "ethnicity",
            ],
            "clinical": [
                "BMI_category",
                "cardiometabolic_status",
                "is_smoker",
                "takes_medicine",
                "stool_consistency",
                "has_fecal_occult_blood",
            ],
            "microorganisms": [
                "kingdom",
                "phylum",
                "class",
                "order",
                "family",
                "genus",
                "species",
            ],
            "dietary": [
            ],
        },
        "numerical": {
            "demographics": [
                "age",
                "specific_socioeconomic_status",
            ],
            "clinical": [
                "BMI",
                "body_fat_percentage",
                "waist_circumference",
                "total_cholesterol",
                "HDL",
                "LDL",
                "VLDL",
                "triglycerides",
                "adiponectin",
                "glucose",
                "insulin",
                "HbA1c",
                "HOMA_IR",
                "hs_CRP",
                "systolic_blood_pressure",
                "diastolic_blood_pressure",
                "MET_min_week",
            ],
            "microorganisms": {
                "alpha_diversity": [
                    "richness",
                    "shannon_index",
                    "simpson_index",
                ],
                "beta_diversity": [
                    "weighted_unifrac",
                    "unweighted_unifrac",
                ],
            },
            "dietary": [
                "calorie_intake",
                "fiber",
                "per_protein",
                "per_animal_protein",
                "per_carbohydrates",
                "per_total_fat",
                "per_saturated_fat",
                "per_monounsaturated_fat",
                "per_polyunsaturated_fat",
            ],
        },
    }

def there_are_variables() -> bool:
    """
    Check if the variables have been loaded.
    Returns True if variables are loaded, False otherwise.
    """
    return VARIABLES is not None

def get_categorical_demo_clin_variables() -> list[str]:
    """
    Returns a list of all categorical demographic and clinical variables.
    """
    return VARIABLES["categorical"]["demographics"] + VARIABLES["categorical"]["clinical"]

def get_categorical_demographic_variables() -> list[str]:
    """
    Returns a list of all categorical demographic variables.
    """
    return VARIABLES["categorical"]["demographics"]

def get_categorical_clinical_variables() -> list[str]:
    """
    Returns a list of all categorical clinical variables.
    """
    return VARIABLES["categorical"]["clinical"]

def get_numerical_demo_clin_micr_variables() -> list[str]:
    """
    Returns a list of all numerical demographic, clinical, and microorganisms variables.
    """
    return (
        VARIABLES["numerical"]["demographics"]
        + VARIABLES["numerical"]["clinical"]
        + VARIABLES["numerical"]["microorganisms"]["alpha_diversity"]
    )

def get_alpha_diversity_variables() -> list[str]:
    """
    Returns a list of all alpha diversity metrics.
    """
    return VARIABLES["numerical"]["microorganisms"]["alpha_diversity"]

def get_beta_diversity_variables() -> list[str]:
    """
    Returns a list of all beta diversity metrics.
    """
    return VARIABLES["numerical"]["microorganisms"]["beta_diversity"]

def get_categorical_microorganisms_variables() -> list[str]:
    """
    Returns a list of all categorical microorganisms variables.
    """
    return VARIABLES["categorical"]["microorganisms"]