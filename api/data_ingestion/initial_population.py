from itertools import product
from datetime import date, timedelta

from entities.dimensions.dim_clinical_category import Dim_Clinical_Category
from entities.dimensions.dim_date import Dim_Date
from entities.dimensions.dim_location import Dim_Location
from entities.dimensions.dim_microorganism import Dim_Microorganism
from entities.dimensions.dim_study import Dim_Study
from entities.dimensions.dim_subject import Dim_Subject
from entities.dimensions.dim_user import Dim_User
from entities.dimensions.enums import Enum_BMI_Category, Enum_Cardiometabolic_Status, Enum_Yes_No, Enum_Stool_Consistency

from entities.fact_tables.fact_clinical_data import Fact_Clinical_Data
from entities.fact_tables.fact_study_enrollment import Fact_Study_Enrollment
from entities.fact_tables.fact_present_OTU import Fact_Present_OTU
from entities.fact_tables.fact_selected_OTU import Fact_Selected_OTU
from entities.fact_tables.fact_beta_diversity_registry import Fact_Beta_Diversity_Registry

from repositories.dimensions import dim_date_repository, dim_location_repository, dim_clinical_category_repository, dim_study_repository, dim_user_repository, dim_subject_repository, dim_microorganism_repository
from repositories.fact_tables import fact_clinical_data_repository, fact_present_OTU_repository, fact_selected_OTU_repository, fact_study_enrollment_repository, fact_beta_diversity_registry_repository

def populate_mock_data_isolated() -> None:
    """
    Create one row for each model. 
    This is used for testing purposes only.
    It should be executed independently of static data population.
    """
    # Date
    date = Dim_Date(
        day=2,
        month=1,
        year=1000
    )

    # Locations
    location_full = Dim_Location(
        place = "Pasto", 
        region_of_country = "Nariño",
        country = "Colombia",
        area_type = "Urban",
        latitude = 1.2136,
        longitude = -77.2812
    )

    location_optional = Dim_Location(
        country = "Colombia", 
        latitude = 4.5709,
        longitude = -74.2973
    )

    # Clinical categories
    clinical_category_full = Dim_Clinical_Category(
        BMI_category = "Normoweight", 
        cardiometabolic_status = "Healthy", 
        is_smoker = "No", 
        takes_medicine = "No", 
        stool_consistency = "Normal",
        has_fecal_occult_blood = "No"
    )

    clinical_category_optional = Dim_Clinical_Category(
        cardiometabolic_status = "Abnormal"
    )

    # User
    user = Dim_User(
        username = "User",
        password_hash = "User1234!",
        role = "User"
    )

    # Studies
    study_full = Dim_Study(
        start_date_id = 10000102, 
        finish_date_id = 10000102, 
        user_id = 1, 
        name = "Pilot Study",
        description = "A pilot study to test the microbiota analysis pipeline.",
    )

    study_optional = Dim_Study(
        start_date_id = 10000102,
        finish_date_id = 10000102,
        user_id = 1,
        name = "Pilot Study 2",
    )

    # Subjects
    subject_full = Dim_Subject(
        place_of_origin_id = 1, 
        id_from_study = "Sample_1", 
        age = 25, 
        age_range = "20-29", 
        general_age_range = "18-40",
        sex = "Female", 
        socioeconomic_status = 'Low',
        specific_socioeconomic_status = 2,
        ethnicity = "Mestizo"
    )

    subject_optional = Dim_Subject(
        place_of_origin_id = 1, 
        id_from_study = "Sample_2", 
        age = 30, 
        age_range = "30-39",
        general_age_range = "18-40",
        sex = "Male"
    )

    # Microorganisms
    microorganism_full = Dim_Microorganism(
        kingdom = "Bacteria",
        phylum = "Firmicutes",
        class_ = "Bacilli",
        order = "Lactobacillales",
        family = "Lactobacillaceae",
        genus = "Lactobacillus",
        species = "Lactobacillus rhamnosus",
    )

    microorganism_optional = Dim_Microorganism(
        kingdom = "Bacteria", 
        phylum = "Firmicutes", 
    )
    
    # Clinical data
    clinical_data_full = Fact_Clinical_Data(
        subject_id = 1, 
        clinical_category_id = 1, 
        date_id = 20250415, 
        BMI = 22.5, 
        body_fat_percentage = 18.0,
        waist_circumference = 70.0, 
        total_cholesterol = 180.5, 
        HDL = 50.0,
        LDL = 100.0,
        VLDL = 20.0,
        triglycerides = 150.0,
        adiponectin = 10.0,
        glucose = 90.0, 
        insulin = 10.0,
        HbA1c = 5.5,
        HOMA_IR = 2.0,
        hs_CRP = 1.0,
        systolic_blood_pressure = 110, 
        diastolic_blood_pressure = 70,
        MET_min_week = 150.0,
    )

    clinical_data_optional = Fact_Clinical_Data(
        subject_id = 2, 
        clinical_category_id = 2, 
        date_id = 20250415,
    )

    # Selected OTU
    selected_otu = Fact_Selected_OTU(
        microorganism_id = 1, 
        study_id = 1,
        otu_id = "OTU_1",
        size = 1500
    )

    # Present OTU
    present_otu = Fact_Present_OTU(
        microorganism_id = 1, 
        subject_id = 1, 
        study_id = 1, 
        otu_id = "OTU_1",
        abundance = 1240
    )

    # Study enrollments
    study_enrollment_full = Fact_Study_Enrollment(
        subject_id = 1, 
        study_id = 1, 
        date_id = 20250415, 
        richness = 1000, 
        shannon_index = 0.5,
        simpson_index = 0.8
    )

    study_enrollment_optional = Fact_Study_Enrollment(
        subject_id = 2, 
        study_id = 1, 
    )

    # Beta diversity registry
    beta_diversity_registry = Fact_Beta_Diversity_Registry(
        study_id = 1, 
        date_id = 20250415, 
        index = 0,
        weighted_unifrac = 0.1,
        unweighted_unifrac = 0.2
    )

    # Add all
    dim_date_repository.save_all([date], True)
    dim_location_repository.save_all([location_full, location_optional], True)
    dim_clinical_category_repository.save_all([clinical_category_full, clinical_category_optional], True)
    dim_user_repository.save(user, True)

    dim_study_repository.save_all([study_full, study_optional], True)
    dim_subject_repository.save_all([subject_full, subject_optional], True)
    dim_microorganism_repository.save_all([microorganism_full, microorganism_optional], True)

    fact_clinical_data_repository.save_all([clinical_data_full, clinical_data_optional], True)
    fact_selected_OTU_repository.save(selected_otu, True)
    fact_present_OTU_repository.save(present_otu, True)
    fact_study_enrollment_repository.save_all([study_enrollment_full, study_enrollment_optional], True)
    fact_beta_diversity_registry_repository.save(beta_diversity_registry, True)

def populate_static_data_isolated() -> None:
    """
    Create one row for each model that is part of the static population. 
    This is always done, even for production.
    """
    # Dates
    dates = [
        Dim_Date(
            day=1,
            month=1,
            year=1000  # Default fallback date
        )
    ]

    # Generate all dates from 1950-01-01 to 2050-12-31 (YYYY-MM-DD)
    current_date = date(1950, 1, 1)
    end_date = date(2050, 12, 31)

    while current_date <= end_date:
        dates.append(
            Dim_Date(
                day=current_date.day,
                month=current_date.month,
                year=current_date.year
            )
        )
        current_date += timedelta(days=1)

    # Locations
    locations = [
        Dim_Location(
            place = "Medellín",
            region_of_country = "Antioquia", 
            country = "Colombia", 
            area_type = "Urban", 
            latitude = 6.2476, 
            longitude = -75.5658
        ),
        Dim_Location(
            place = "Cali", 
            region_of_country = "Valle del Cauca", 
            country = "Colombia", 
            area_type = "Urban", 
            latitude = 3.4516, 
            longitude = -76.5320
        ),
        Dim_Location(
            place = "Barranquilla", 
            region_of_country = "Atlántico", 
            country = "Colombia", 
            area_type = "Urban", 
            latitude = 11.0041, 
            longitude = -74.8070
        ),
        Dim_Location(
            place = "Bogotá", 
            region_of_country = "Cundinamarca", 
            country = "Colombia", 
            area_type = "Urban", 
            latitude = 4.7110, 
            longitude = -74.0721
        ),
        Dim_Location(
            place = "Bucaramanga", 
            region_of_country = "Santander", 
            country = "Colombia", 
            area_type = "Urban", 
            latitude = 7.1193, 
            longitude = -73.1227
        ),
    ]

    # Clinical categories
    clinical_categories = []
    # Cartesian product of all combinations of the enums
    for bmi, cardio, smoker, meds, stool, blood in product(
        Enum_BMI_Category,
        Enum_Cardiometabolic_Status,
        Enum_Yes_No,
        Enum_Yes_No,
        Enum_Stool_Consistency,
        Enum_Yes_No,
    ):
        clinical_categories.append(
            Dim_Clinical_Category(
                BMI_category = bmi,
                cardiometabolic_status = cardio,
                is_smoker = smoker,
                takes_medicine = meds,
                stool_consistency = stool,
                has_fecal_occult_blood = blood
            )
        )

    # User
    users = [
        Dim_User(
            username = "admin", 
            password_hash = "Admin1234!",
            role = "Admin"
        ),
        Dim_User(
            username = "analyst",
            password_hash = "Analyst1234!",
            role = "User"
        )
    ]

    # Study
    study = Dim_Study(
        start_date_id = 20140601,
        finish_date_id = 20141201, 
        user_id = 1, 
        name = "Colombian Microbiota Study",
        description = "A study to analyze the microbiota of Colombian individuals.",
    )

    dim_date_repository.save_all(dates, True)
    dim_location_repository.save_all(locations, True)
    dim_clinical_category_repository.save_all(clinical_categories, True)
    dim_user_repository.save_all(users, True)
    dim_study_repository.save(study, True)