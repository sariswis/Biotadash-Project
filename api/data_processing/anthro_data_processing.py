import pandas as pd
from services.logger_service import get_configured_logger

logger = get_configured_logger(__name__)

# Globals (loaded once at startup)
df = None

def load_data(num_rows: int = None) -> pd.DataFrame:
    """
    Load anthropometric data from CSV files and preprocess it.
    This function reads the anthropometric data and biosample data, cleans it,
    and returns a DataFrame with the combined data.
    """
    global df
    logger.info("Loading anthropometric data...")
    # Load anthropometric data
    df_anthro = pd.read_csv("data_processing/data/anthro_data.meta", sep='\t', nrows=num_rows)
    df_anthro = _clean_df(df_anthro)

    # Load biosample data
    df_bio = pd.read_csv("data_processing/data/biosample_data.csv", sep=',', nrows=num_rows)
    df_bio = _clean_df(df_bio)

    # Drop overlapping columns in df to avoid duplication
    df_bio.drop(columns=[col for col in df_bio.columns if col in df_anthro.columns], inplace=True)

    # Concatenate both DataFrames side by side
    df = pd.concat([df_anthro.reset_index(drop=True), df_bio.reset_index(drop=True)], axis=1)
    return df

def _clean_df(df: pd.DataFrame) -> pd.DataFrame:
    """
    Clean the DataFrame by filling missing values, renaming columns, and dropping unused columns.
    This function processes the DataFrame to ensure it is ready for ingestion into the database.
    It handles missing values, renames columns to standard names, and drops unnecessary columns.
    """
    # Fill missing values
    for col in df.columns:
        if df[col].isna().any():
            if df[col].dtype in ['float64', 'int64']:
                # With mean for numeric columns
                df[col] = df[col].fillna(df[col].mean())
            elif df[col].dtype == 'object':
                # With 'Unknown' for categorical columns
                df[col] = df[col].fillna("Unknown")
    
    # Replace spaces and hyphens with underscores in column names
    df.columns = [col.replace(' ', '_').replace('-', '_') for col in df.columns]

    # Convert column names to lowercase if not all uppercase letters
    df.columns = [col.lower() if not col.isupper() else col for col in df.columns]

    # Drop unused columns
    columns_to_drop = [
        # Diet columns
        "fiber", "per_protein", "per_animal_protein", "per_total_fat",
        "per_saturated_fat", "per_monoinsaturated_fat", "per_polyunsaturated_fat",
        "per_carbohydrates", "calorie_intake", 
        # Irrelevant columns
        "biomaterial_provider", "isolate",  "population", "tissue",
    ]

    df.drop(columns=columns_to_drop, inplace=True, errors='ignore')

    # Replace with standard column names
    column_mapping = {
        "ID": "id_from_study",
        "sample": "id_from_study",

        "city": "place",
        "socioeconomic": "specific_socioeconomic_status",
        "age_range": "general_age_range",
        "cholesterol": "total_cholesterol",

        "hscrp": "hs_CRP",
        "hs_crp": "hs_CRP",

        'glycosylated_hg': 'HbA1c',
        'hb1ac': 'HbA1c',
        
        "hiden_blood": "has_fecal_occult_blood",
        "systolic_bp": "systolic_blood_pressure",
        "diastolic_bp": "diastolic_blood_pressure",
        
        "bmi": "BMI",
        "body_mass_index": "BMI",

        "bmi_class": "BMI_category",
        "body_fat": "body_fat_percentage",
        "waist": "waist_circumference",

        "medicament": "takes_medicine", 
        "medicament_use": "takes_medicine",

        "met_min_week": "MET_min_week",
        "smoker": "is_smoker",
    }

    df.rename(columns=lambda x: column_mapping.get(x, x), inplace=True)

    # Replace underscores with hyphens in 'general_age_range' column
    if 'general_age_range' in df.columns:
        df['general_age_range'] = df['general_age_range'].str.replace('_', '-')

    # Coerce 'systolic_blood_pressure' to integer type
    if 'systolic_blood_pressure' in df.columns:
        df['systolic_blood_pressure'] = pd.to_numeric(df['systolic_blood_pressure'], errors='coerce').astype(int)
    
    # Correct names (match enumerations, have accents, etc.)
    df.replace(
        {
            'place': {
                'Medellin': 'Medellín', 
                'Bogota': 'Bogotá'
            }, 
            'sex': {
                'male': 'Male',
                'female': 'Female'
            },
            'has_fecal_occult_blood': {
                'Positive': 'Yes',
                'Negative': 'No'
            },
            "BMI_category": {
                "Lean": "Normoweight",
            }
        }, inplace=True)
    
    # Obtain 'age_range' from 'age' and 'sex'
    if "age" in df.columns and "sex" in df.columns:
        # Create bins dynamically (5-year intervals)
        min_age = df['age'].min()
        max_age = df['age'].max()
        start_age = (min_age // 5) * 5
        end_age = ((max_age // 5) + 1) * 5
        bins = list(range(start_age, end_age + 1, 5))
        labels = [f"{bins[i]}-{bins[i+1]-1}" for i in range(len(bins) - 1)]

        # Assign new column
        df['age_range'] = pd.cut(df['age'], bins=bins, labels=labels, right=False, include_lowest=True)

    # Obtain general socioeconomic status
    if 'specific_socioeconomic_status' in df.columns:
        df['socioeconomic_status'] = df['specific_socioeconomic_status'].replace({
            1: 'Low',
            2: 'Low',
            3: 'Medium',
            4: 'Medium',
            5: 'High',
            6: 'High',
        })

    return df