# Configuration (clés API, etc.)
import os
from dotenv import load_dotenv

load_dotenv()  # Charge les variables depuis un fichier `.env`

MISTRAL_API_KEY = os.getenv("MISTRAL_API_KEY")