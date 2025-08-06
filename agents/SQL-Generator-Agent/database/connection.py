import urllib
from langchain_community.utilities import SQLDatabase
from config.config import Config

def create_database_connection():
    params = urllib.parse.quote_plus(
        r"DRIVER={ODBC Driver 17 for SQL Server};"
        r"SERVER=localhost;"
        r"DATABASE=ParcVentes;"
        r"Trusted_Connection=yes;"
    )
    return SQLDatabase.from_uri(
        f"mssql+pyodbc:///?odbc_connect={params}",
    )