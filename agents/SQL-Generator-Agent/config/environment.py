import os
from dotenv import load_dotenv

def load_environment():
    load_dotenv()
    return os.getenv("MISTRAL_API_KEY")
