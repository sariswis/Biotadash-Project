import secrets
from os import getenv
from dotenv import load_dotenv
from services.logger_service import get_configured_logger

logger = get_configured_logger(__name__)

SECRET_KEY = None
JWT_SIGNING_ALGORITHM = None
ACCESS_TOKEN_EXPIRE_MINUTES = None

DB_INITIAL_POPULATION_SECRET = None
POSTGRES_USER = None
POSTGRES_PASSWORD = None
POSTGRES_HOST = None
POSTGRES_PORT = None
POSTGRES_DB = None
DB_ECHO = None

def get_env_variable(var_name: str, default: str, show_default: bool = False) -> str:
    """
    Get an environment variable with a default value.
    Logs a warning if the variable is not set.
    """
    value = getenv(var_name)
    if value is None:
        logger.warning(f"{var_name} environment variable not set." + (f" Defaulting to {default}." if show_default else " Using default."))
        return default
    return value

def get_numeric_env_variable(var_name: str, default: int, show_default: bool = False) -> int:
    """
    Get a numeric environment variable with a default value.
    Verifies that the value is a positive integer.
    Logs a warning if the variable is not set or invalid.
    """
    try:
        value = int(getenv(var_name))
        if value <= 0:
            raise ValueError
        return value
    except (TypeError, ValueError):
        logger.warning(f"{var_name} environment variable not set." + (f" Defaulting to {default}." if show_default else " Using default."))
        return default

def load_env_variables() -> None:
    """
    Load environment variables from .env file.
    If not set, use default values.
    """
    global SECRET_KEY, JWT_SIGNING_ALGORITHM, ACCESS_TOKEN_EXPIRE_MINUTES
    global DB_INITIAL_POPULATION_SECRET, POSTGRES_USER, POSTGRES_PASSWORD, POSTGRES_HOST, POSTGRES_PORT, POSTGRES_DB, DB_ECHO
    load_dotenv()

    SECRET_KEY = get_env_variable("SECRET_KEY", secrets.token_hex(32))
    JWT_SIGNING_ALGORITHM = get_env_variable("JWT_SIGNING_ALGORITHM", "HS256", show_default=True)
    ACCESS_TOKEN_EXPIRE_MINUTES = get_numeric_env_variable("ACCESS_TOKEN_EXPIRE_MINUTES", 30, show_default=True)

    DB_INITIAL_POPULATION_SECRET = get_env_variable("DB_INITIAL_POPULATION_SECRET", "biotadash")
    POSTGRES_USER = get_env_variable("POSTGRES_USER", "postgres")
    POSTGRES_PASSWORD = get_env_variable("POSTGRES_PASSWORD", "postgres")
    POSTGRES_HOST = get_env_variable("POSTGRES_HOST", "localhost")
    POSTGRES_PORT = get_numeric_env_variable("POSTGRES_PORT", 5432)
    POSTGRES_DB = get_env_variable("POSTGRES_DB", "biotadashDB")
    DB_ECHO = get_env_variable("DB_ECHO", "False").lower() == "true"

def get_secret_key() -> str:
    """
    Get the secret key for JWT signing.
    """
    if SECRET_KEY is None:
        load_env_variables()
    return SECRET_KEY

def get_JWT_signing_algorithm() -> str:
    """
    Get the signing algorithm for JWT.
    """
    if JWT_SIGNING_ALGORITHM is None:
        load_env_variables()
    return JWT_SIGNING_ALGORITHM

def get_access_token_expire_minutes() -> int:
    """
    Get the access token expiration time in minutes.
    """
    if ACCESS_TOKEN_EXPIRE_MINUTES is None:
        load_env_variables()
    return ACCESS_TOKEN_EXPIRE_MINUTES

def get_db_initial_population_secret() -> str:
    """
    Get the secret for initial database population.
    """
    if DB_INITIAL_POPULATION_SECRET is None:
        load_env_variables()
    return DB_INITIAL_POPULATION_SECRET

def get_db_config() -> dict:
    """
    Get the database configuration.
    Returns a dictionary with database connection parameters.
    """
    global POSTGRES_USER, POSTGRES_PASSWORD, POSTGRES_HOST, POSTGRES_PORT, POSTGRES_DB, DB_ECHO
    if any(v is None for v in [POSTGRES_USER, POSTGRES_PASSWORD, POSTGRES_HOST, POSTGRES_PORT, POSTGRES_DB, DB_ECHO]):
        load_env_variables()
    return {
        "username": POSTGRES_USER,
        "password": POSTGRES_PASSWORD,
        "host": POSTGRES_HOST,
        "port": POSTGRES_PORT,
        "database": POSTGRES_DB,
        "echo": DB_ECHO
    }