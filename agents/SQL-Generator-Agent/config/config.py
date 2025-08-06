class Config:
    MAX_ITERATIONS = 300
    EXECUTION_TIMEOUT = 300.0
    SQL_DIALECT = "mssql"
    TOP_K = 10

    # Configuration flexible pour TOP K
    ALLOW_CUSTOM_LIMIT = True
    # Nouvelles configurations
    VALIDATE_SCHEMA = True
    DEBUG_MODE = True
    RETRY_ON_ERROR = True
    MAX_RETRIES = 3