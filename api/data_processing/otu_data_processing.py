import numpy as np
import pandas as pd
import anbiopy as an
from services.logger_service import get_configured_logger

logger = get_configured_logger(__name__)

# Globals (loaded once at startup)
df = None
df_meta = None
tree_string = None

def load_data(num_data_rows: int = None) -> tuple[pd.DataFrame, pd.DataFrame, list]:
    """
    Load OTU data from CSV files and preprocess it.
    This function reads the OTU data and metadata, cleans them,
    and returns a DataFrame with the OTU data, a DataFrame with the metadata,
    and a list of beta diversity metrics.
    """
    global df, df_meta
    logger.info("Loading OTU data...")
    # Load OTU data
    df = pd.read_csv("data_processing/data/otu_data.otus", nrows=num_data_rows, sep='\t', index_col=0)
    df = _clean_matrix(df)

    # Load metadata (taxonomy)
    df_meta = pd.read_csv("data_processing/data/otu_taxonomy.taxonomy", sep='\t')
    df_meta = _clean_meta_df(df_meta)

    betas = calculate_beta_diversity_metrics(df)
    return df, df_meta, betas

def _clean_matrix(df: pd.DataFrame) -> pd.DataFrame:
    """
    Clean the OTU DataFrame by filling missing values and renaming columns.
    This function processes the DataFrame to ensure it is ready for ingestion into the database.
    It handles missing values by filling them with zero and renames columns to standard names.
    """
    # Fill missing values
    for col in df.columns:
        if df[col].isna().any():
            # With zero
            df[col] = df[col].fillna(0)

    return df

def _clean_meta_df(df: pd.DataFrame) -> pd.DataFrame:
    """
    Clean the metadata DataFrame by filling missing values, renaming columns, and parsing taxonomy.
    This function processes the DataFrame to ensure it is ready for ingestion into the database.
    It handles missing values, renames columns to standard names, and parses taxonomy strings into separate columns.
    """
    # Fill missing values
    for col in df.columns:
        if df[col].isna().any():
            if df[col].dtype in ['float64', 'int64']:
                # With median for numeric columns
                df[col] = df[col].fillna(df[col].median())
            elif df[col].dtype == 'object':
                # With 'Unknown' for categorical columns
                df[col] = df[col].fillna("Unknown")
    
    # Replace spaces and hyphens with underscores in column names
    df.columns = [col.replace(' ', '_').replace('-', '_') for col in df.columns]

    # Convert column names to lowercase if not all uppercase letters
    df.columns = [col.lower() if not col.isupper() else col for col in df.columns]
    
    # Replace with standard column names
    column_mapping = {
        "OTU": "otu_id",
    }

    df.rename(columns=lambda x: column_mapping.get(x, x), inplace=True)

    # Parse taxonomy strings into separate columns
    taxonomy_df = df['taxonomy'].apply(_parse_taxonomy).apply(pd.Series)
    df = pd.concat([df, taxonomy_df], axis=1)

    # Drop the original taxonomy column
    df.drop(columns=['taxonomy'], inplace=True)
    
    return df

def _parse_taxonomy(taxonomy_string: str) -> dict:
    """
    Parse a taxonomy string into a dictionary with standard keys.
    The taxonomy string is expected to be in the format:
    "k__Kingdom;p__Phylum;c__Class;o__Order;f__Family;g__Genus;s__Species"
    If a level is not present, it will be set to 'Unknown'.
    """
    taxonomy_dict = {
        'kingdom': 'Unknown', 
        'phylum': 'Unknown', 
        'class': 'Unknown', 
        'order': 'Unknown', 
        'family': 'Unknown', 
        'genus': 'Unknown', 
        'species': 'Unknown'
    }
    
    tax_levels = taxonomy_string.split(';')

    prefixes = {
        'k__': 'kingdom',
        'p__': 'phylum',
        'c__': 'class',
        'o__': 'order',
        'f__': 'family',
        'g__': 'genus',
        's__': 'species'
    }
    
    for level in tax_levels:
        level = level.strip()
        if not level:  # Skip empty strings
            continue
            
        # Find which prefix this level has
        for prefix, column in prefixes.items():
            if level.startswith(prefix):
                # Remove the prefix and store the value
                taxonomy_dict[column] = level[len(prefix):]
                break
    
    return taxonomy_dict

def calculate_beta_diversity_metrics(df: pd.DataFrame) -> list:
    """
    Calculate beta diversity metrics for the given DataFrame.
    """
    global tree_string

    with open('data_processing/data/tree_data.tre', 'r') as file:
        tree_string = file.read().strip()

    betas = an.beta_diversities(df, metrics=['weighted_unifrac', 'unweighted_unifrac'], tree_string=tree_string)
    return betas

def _shannon_diversity(row: pd.Series) -> float:
    """
    Calculate Shannon Diversity Index for a given row.
    The Shannon Diversity Index is a measure of the diversity in a community,
    taking into account both the number of species and their relative abundance.
    """
    # Remove zero values to avoid log(0)
    p = row[row > 0] / row[row > 0].sum()
    return -np.sum(p * np.log(p))

def _simpson_diversity(row: pd.Series) -> float:
    """
    Calculate Simpson Diversity Index for a given row.
    The Simpson Diversity Index is a measure of the diversity in a community,
    focusing on the probability that two randomly selected individuals belong to the same species.
    """
    p = row / row.sum()
    return 1 - np.sum(p**2)

def get_alpha_diversity_metrics_for_df(df: pd.DataFrame) -> dict:
    """
    Calculate alpha diversity metrics for the given DataFrame.
    This function computes the richness, Shannon index, and Simpson index for each row in the DataFrame.
    It returns a dictionary with these metrics.
    """
    richness = (df > 0).sum(axis=1)
    shannon_index = df.apply(_shannon_diversity, axis=1)
    simpson_index = df.apply(_simpson_diversity, axis=1)
    
    return {
        'richness': richness.tolist(),
        'shannon_index': shannon_index.tolist(),
        'simpson_index': simpson_index.tolist()
    }