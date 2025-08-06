import json
import os
from mistralai import Mistral
import uuid
from dotenv import load_dotenv
from prompt_builder import build_grafana_prompt

# Chargement du datasource sélectionné
def load_datasource():
    try:
        with open('C:/Users/LENOVO/Desktop/Stage_KPIT/Projet_Grafana/data/selected_datasource.json') as f:
            return json.load(f)
    except FileNotFoundError:
        print("❌ Aucun datasource sélectionné. Exécutez d'abord data_source_grafana.py")
        exit()

def load_generated_query(path="../data/generated_query.sql") -> str:
    """
    Charge la requête SQL générée depuis le fichier.
    """
    try:
        with open(path, "r", encoding="utf-8") as f:
            query = f.read().strip()
        return query
    except FileNotFoundError:
        print(f"[ERROR] Le fichier {path} n'existe pas.")
        return ""

load_dotenv()  # Charge les variables depuis .env
MISTRAL_API_KEY = os.getenv("MISTRAL_API_KEY")
if not MISTRAL_API_KEY:
    raise ValueError("Erreur : MISTRAL_API_KEY manquante dans .env")


client = Mistral(api_key=MISTRAL_API_KEY)

def ask_mistral(user_text):
    datasource = load_datasource() 
    sql_query= load_generated_query()
    dashboard_uid = str(uuid.uuid4())
    # Prompt simple
    prompt = prompt = build_grafana_prompt(user_text, sql_query, datasource ,dashboard_uid)
    # Appel API
    response = client.chat.complete(
        model="mistral-medium-latest",
        messages=[{"role": "user", "content": prompt}]
    )
    
    # Retourne la réponse brute
    return response.choices[0].message.content

# TEST SIMPLE
if __name__ == "__main__":
    # Votre demande
    user_request = """Create a Grafana dashboard with one panel:  

#### Panel 1 (Products)  
- Title: "Sales by Product"  
- Type: Time Series  
- Colors:  Pink    
 """
    
    # Appel à Mistral
    print("Demande:", user_request)
    print("\nRéponse Mistral:")
    result = ask_mistral(user_request)
    print(result)