import itertools
import pandas as pd

from data_processing import otu_data_processing

from entities.dimensions.dim_microorganism import Dim_Microorganism
from entities.fact_tables.fact_study_enrollment import Fact_Study_Enrollment
from entities.fact_tables.fact_present_OTU import Fact_Present_OTU
from entities.fact_tables.fact_selected_OTU import Fact_Selected_OTU
from entities.fact_tables.fact_beta_diversity_registry import Fact_Beta_Diversity_Registry

from repositories.dimensions import dim_microorganism_repository, dim_subject_repository, dim_study_repository
from repositories.fact_tables import fact_selected_OTU_repository, fact_present_OTU_repository, fact_study_enrollment_repository, fact_beta_diversity_registry_repository

def _ingest_microrganisms_isolated(df: pd.DataFrame) -> None:
    """
    Ingest microorganisms data into the database.
    This function processes the DataFrame containing microorganisms data and saves it to the database.
    It extracts relevant fields and creates Dim_Microorganism entities for each row.
    """
    # Step 1: Deduplicate input rows
    df_unique = df.drop_duplicates(subset=[
        "kingdom",
        "phylum",
        "class",
        "order",
        "family",
        "genus",
        "species"
    ])

    microrganisms = []
    for _, row in df_unique.iterrows():
        # Step 2: Check if the row already exists in the database
        row_already_saved = dim_microorganism_repository.find_id_by_attributes(
            row["kingdom"],
            row["phylum"],
            row["class"],
            row["order"],
            row["family"],
            row["genus"],
            row["species"],
            True
        )

        # Step 3: If the row does not exist, create a new entry
        if not row_already_saved:
            microrganisms.append(
                Dim_Microorganism(
                    kingdom = row["kingdom"],
                    phylum = row["phylum"],
                    class_ = row["class"],
                    order = row["order"],
                    family = row["family"],
                    genus = row["genus"],
                    species = row["species"]
                )
            )

    dim_microorganism_repository.save_all(microrganisms, True)

def _ingest_selected_otu_isolated(df: pd.DataFrame) -> None:
    """
    Ingest selected OTU data into the database.
    This function processes the DataFrame containing selected OTU data and saves it to the database.
    It extracts relevant fields and creates Fact_Selected_OTU entities for each row.
    """
    selected_otus = []
    for _, row in df.iterrows():
        selected_otus.append(
            Fact_Selected_OTU(
                microorganism_id = dim_microorganism_repository.find_id_by_attributes(
                    row["kingdom"],
                    row["phylum"],
                    row["class"],
                    row["order"],
                    row["family"],
                    row["genus"],
                    row["species"],
                    True
                ),

                study_id = dim_study_repository.find_id_first_study(True), # Get the first study

                otu_id = row["otu_id"],
                size = row["size"]
            )
        )
        
    fact_selected_OTU_repository.save_all(selected_otus, True)

def _ingest_present_otus_isolated(df: pd.DataFrame) -> None:
    """
    Ingest present OTU data into the database.
    This function processes the DataFrame containing present OTU data and saves it to the database.
    It extracts relevant fields and creates Fact_Present_OTU entities for each row.
    """
    present_otus = []
    microorganism_ids_cache = {} # Key: otu_id, Value: microorganism_id

    study_id = dim_study_repository.find_id_first_study(True) # Get the first study

    for subject_id_from_study, row in df.iterrows():
        # Get subject ID from study-specific ID
        subject_id = dim_subject_repository.find_id_by_id_from_study(study_id, subject_id_from_study, True)

        for otu_id, abundance in row.items():
            if abundance == 0:
                continue  # Skip zero abundances

            cached_microorganism_id = microorganism_ids_cache.get(otu_id)

            if cached_microorganism_id is not None:
                microorganism_id = cached_microorganism_id
            else:
                # Get microorganism_id by joining with Fact_Selected_OTU
                microorganism_id = fact_selected_OTU_repository.find_microorganism_id_by_otu_id_and_study_id(otu_id, study_id, True)

                # Cache the microorganism_id for future use
                microorganism_ids_cache[otu_id] = microorganism_id

            present_otus.append(
                Fact_Present_OTU(
                    microorganism_id = microorganism_id,
                    subject_id = subject_id,
                    study_id = study_id,
                    otu_id = otu_id,
                    abundance = abundance
                )
            )

    fact_present_OTU_repository.save_all(present_otus, True)

def _ingest_study_enrollment_isolated(df: pd.DataFrame) -> None:
    """
    Ingest study enrollment data into the database (only the metrics).
    This function processes the DataFrame containing study enrollment data and saves it to the database.
    It extracts relevant fields and creates Fact_Study_Enrollment entities for each row.
    """
    study_enrollments = []

    metrics = otu_data_processing.get_alpha_diversity_metrics_for_df(df) # Get the metrics
    study_id = dim_study_repository.find_id_first_study(True) # Get the first study

    # Zip subject IDs with metrics
    for (subject_id_from_study, _), richness, shannon_index, simpson_index in zip(
        df.iterrows(), metrics["richness"], metrics["shannon_index"], metrics["simpson_index"]
    ):
        study_enrollments.append(
            Fact_Study_Enrollment(
                subject_id = dim_subject_repository.find_id_by_id_from_study(study_id, subject_id_from_study, True),
                study_id = study_id,
                richness = richness,
                shannon_index = shannon_index,
                simpson_index = simpson_index
            )
        )

    fact_study_enrollment_repository.upsert_all(study_enrollments, True)

def _ingest_beta_diversities_isolated(betas: list) -> None:
    """
    Ingests weighted & unweighted UniFrac beta-diversities for ALL unique subject pairs.
    
    betas[0]: 1-D array of length C(n,2) weighted UniFrac distances
    betas[1]: 1-D array of length C(n,2) unweighted UniFrac distances
    """
    study_id = dim_study_repository.find_id_first_study(True)
    subject_ids = dim_subject_repository.find_all_ids_by_study_id(study_id, True) 

    # Build all unique (i<j) subject-ID pairs
    pairs = list(itertools.combinations(subject_ids, 2))
    
    if len(pairs) != betas[0].shape[0] or betas[0].shape != betas[1].shape:
        raise ValueError(f"Expected {len(pairs)} β-values but got {betas[0].shape[0]}")
    
    objs = []
    for (subj1, subj2), w_unifrac, uw_unifrac in zip(pairs, betas[0], betas[1]):
        objs.append(
            Fact_Beta_Diversity_Registry(
                study_id = study_id,
                subject_1_id = subj1,
                subject_2_id = subj2,
                weighted_unifrac = w_unifrac,
                unweighted_unifrac = uw_unifrac,
            )
        )
    
    fact_beta_diversity_registry_repository.save_all(objs, True)

def ingest_data_isolated(df: pd.DataFrame, df_meta: pd.DataFrame, betas: list) -> None:
    """
    Ingests all OTU data into the database.
    This function processes the DataFrame containing OTU data and saves it to the database.
    It extracts relevant fields and creates entities for microorganisms, selected OTU, present OTU, study enrollment, and beta-diversities.
    """
    _ingest_microrganisms_isolated(df_meta)
    _ingest_selected_otu_isolated(df_meta)
    _ingest_present_otus_isolated(df)
    _ingest_study_enrollment_isolated(df)
    _ingest_beta_diversities_isolated(betas)