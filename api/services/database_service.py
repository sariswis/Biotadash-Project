from persistence import database_config
from data_processing import anthro_data_processing, otu_data_processing
from data_ingestion import initial_population, anthro_data_ingestion, otu_data_ingestion
from repositories import health_repository
from services.logger_service import get_configured_logger

logger = get_configured_logger(__name__)

def initialize_database() -> None:
    """
    Initialize the database engine and create tables if needed.
    """
    database_config.initialize_database()

def populate_database_isolated() -> None:
    """
    Populate database with static and ingested data, also clearing tables.
    It uses an isolated database engine to avoid conflicts with other operations.
    """
    try:
        logger.info("Populating database...")
        # Step 1: Clear all tables
        logger.info("Clearing all tables...")
        database_config.clear_all_tables_isolated()

        # Step 2: Populate static data
        logger.info("Populating static data...")
        initial_population.populate_static_data_isolated()
        # initial_population.populate_mock_data_isolated() # Uncomment for testing purposes
        
        # Step 3: Load data
        logger.info("Loading data...")
        df_anthro = anthro_data_processing.load_data()
        df_otu, df_meta, betas = otu_data_processing.load_data()
        
        # Step 4: Ingest data into the database
        logger.info("Ingesting data into the database...")
        anthro_data_ingestion.ingest_data_isolated(df_anthro)
        otu_data_ingestion.ingest_data_isolated(df_otu, df_meta, betas)

        logger.info("Database populated successfully.")

    except Exception as e:
        logger.error(f"Error while populating the database: {e}")

def clear_all_tables_isolated() -> None:
    """
    Clear all tables and reset autoincremental sequences in the database.
    It uses an isolated database engine to avoid conflicts with other operations.
    """
    try:
        logger.info("Clearing all tables...")
        database_config.clear_all_tables_isolated()
        logger.info("All tables cleared successfully.")
    except Exception as e:
        logger.error(f"Error while clearing tables: {e}")
        raise e
    
def is_healthy() -> bool:
    """
    Perform a health check on the database.
    """
    return health_repository.get_db_health_check() == 1