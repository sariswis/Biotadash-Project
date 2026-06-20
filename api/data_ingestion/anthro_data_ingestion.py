import pandas as pd

from entities.dimensions.dim_subject import Dim_Subject
from entities.fact_tables.fact_clinical_data import Fact_Clinical_Data
from entities.fact_tables.fact_study_enrollment import Fact_Study_Enrollment

from repositories.dimensions import dim_location_repository, dim_subject_repository, dim_clinical_category_repository, dim_study_repository
from repositories.fact_tables import fact_clinical_data_repository, fact_study_enrollment_repository

def _ingest_subjects_isolated(df: pd.DataFrame) -> list[int]:
    """
    Ingest subjects data into the database.
    This function processes the DataFrame containing subject data and saves it to the database.
    It extracts relevant fields and creates Dim_Subject entities for each row.
    """
    subjects = []
    for _, row in df.iterrows():
        subjects.append(
            Dim_Subject(
                place_of_origin_id = dim_location_repository.find_id_by_place(row["place"], True),
                
                id_from_study = row["id_from_study"],
                age = row["age"],
                age_range = row["age_range"],
                general_age_range = row["general_age_range"],
                sex = row["sex"],
                socioeconomic_status = row["socioeconomic_status"],
                specific_socioeconomic_status = row["specific_socioeconomic_status"],
                ethnicity = row["ethnicity"]
            )
        )

    subject_ids = dim_subject_repository.save_all(subjects, True)
    return subject_ids

def _ingest_study_enrollment_isolated(subject_ids: list[int]) -> None:
    """
    Ingest study enrollment data into the database (only the foreign keys).
    This function processes the list of subject IDs and saves them to the Fact_Study_Enrollment table.
    It extracts relevant information and creates Fact_Study_Enrollment entities.
    """
    study_enrollments = []

    study_id = dim_study_repository.find_id_first_study(True) # Get the first study

    for obtained_subject_id in subject_ids:
        study_enrollments.append(
            Fact_Study_Enrollment(
                subject_id = obtained_subject_id,
                study_id = study_id,
            )
        )

    fact_study_enrollment_repository.save_all(study_enrollments, True)

def _ingest_clinical_data_isolated(df: pd.DataFrame) -> None:
    """
    Ingest clinical data into the database.
    This function processes the DataFrame containing clinical data and saves it to the database.
    It extracts relevant fields and creates Fact_Clinical_Data entities for each row.
    """
    study_id = dim_study_repository.find_id_first_study(True)  # Get the first study
    clinical_data = []
    for _, row in df.iterrows():
        clinical_data.append(
            Fact_Clinical_Data(
                subject_id = dim_subject_repository.find_id_by_id_from_study(study_id, row["id_from_study"], True),

                clinical_category_id = dim_clinical_category_repository.find_id_by_attributes(
                    row["BMI_category"],
                    row["cardiometabolic_status"],
                    row["is_smoker"],
                    row["takes_medicine"],
                    row["stool_consistency"],
                    row["has_fecal_occult_blood"],
                    True
                ),
                
                date_id = dim_study_repository.find_start_date_id_by_id(1, True), # Get the first study
                
                BMI = row["BMI"],
                body_fat_percentage = row["body_fat_percentage"],
                waist_circumference = row["waist_circumference"],
                total_cholesterol = row["total_cholesterol"],
                HDL = row["HDL"],
                LDL = row["LDL"],
                VLDL = row["VLDL"],
                triglycerides = row["triglycerides"],
                adiponectin = row["adiponectin"],
                glucose = row["glucose"],
                insulin = row["insulin"],
                HbA1c = row["HbA1c"],
                HOMA_IR = row["HOMA_IR"],
                hs_CRP = row["hs_CRP"],
                systolic_blood_pressure = row["systolic_blood_pressure"],
                diastolic_blood_pressure = row["diastolic_blood_pressure"],
                MET_min_week = row["MET_min_week"]
            )
        )
    
    fact_clinical_data_repository.save_all(clinical_data, True)

def ingest_data_isolated(df: pd.DataFrame) -> None:
    """
    Ingest data from a DataFrame into the database.
    This function processes the DataFrame and saves subjects and clinical data to the database.
    """
    subject_ids = _ingest_subjects_isolated(df)
    _ingest_study_enrollment_isolated(subject_ids)
    _ingest_clinical_data_isolated(df)