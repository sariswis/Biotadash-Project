from contextlib import contextmanager
from typing import Generator
from sqlalchemy import text
from sqlalchemy.engine import URL
from sqlmodel import SQLModel, create_engine, Session

from services import env_variables_service
from services.logger_service import get_configured_logger

# Import database tables for addding them to metadata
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

logger = get_configured_logger(__name__)

# Database configuration
engine = None
bulk_engine = None

def initialize_database() -> None:
    """
    Initialize the database engine and create tables if needed.
    """
    global engine, bulk_engine

    if engine is None:
        db_config = env_variables_service.get_db_config()
        database_url = URL.create(
            "postgresql",
            username = db_config["username"],
            password = db_config["password"],
            host = db_config["host"],
            database = db_config["database"],
        )
        engine = create_engine(database_url, echo = db_config["echo"])

        bulk_engine = create_engine(
            database_url, 
            echo = db_config["echo"],
            pool_size = 10,
            max_overflow = 5,
            pool_pre_ping = True, # Verify connections before use
            pool_recycle = 3600, # Recycle connections every hour
        )

    SQLModel.metadata.create_all(engine)

@contextmanager
def get_session(use_bulk_engine: bool = False) -> Generator[Session, None, None]:
    """
    Get a session for database operations.
    Provide a transactional scope around a series of operations.
    """
    selected_engine = bulk_engine if use_bulk_engine else engine
    with Session(selected_engine) as session:
        yield session

def clear_all_tables_isolated() -> None:
    """
    Delete the content from all tables in the correct order using SQLModel metadata.
    """
    with get_session(True) as session:
        # Delete in reverse order to respect foreign key constraints
        for table in reversed(SQLModel.metadata.sorted_tables):
            session.exec(table.delete())
        session.commit()

        # Reset sequences for autoincremented primary keys
        for table in SQLModel.metadata.sorted_tables:
            for column in table.columns:
                if column.primary_key and column.autoincrement and column.name == 'id':
                    sequence_name = f"{table.name}_{column.name}_seq"
                    try:
                        session.exec(text(f'ALTER SEQUENCE "{sequence_name}" RESTART WITH 1'))
                    except Exception as e:
                        logger.error(f"Cannot reset {sequence_name}: {e}")
        session.commit()