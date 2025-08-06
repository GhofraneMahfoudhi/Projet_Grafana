from config.environment import load_environment
from database.connection import create_database_connection
from llm.mistral_llm import CustomMistralLLM
from agent.executor import setup_agent_executor
from database.generated_query import save_generated_query

if __name__ == "__main__":
    try:
        print("🚀 Starting the SQL Agent...")
        
        # Configuration
        api_key = load_environment()
        llm = CustomMistralLLM(api_key=api_key, model_name="mistral-medium-latest")
        db = create_database_connection()
        agent_executor = setup_agent_executor(llm, db)
        
        # Test de connexion
        print("✅ Agent successfully initialized")
        
        # Requête de test
        query = "What are the names of the customers who made purchases after January 1st, 2023?"
        print(f"📝 Question: {query}")
        
        # Exécution
        response = agent_executor.invoke({"input": query})
        generated_sql = response["output"]
        
        # Sauvegarde
        save_generated_query(generated_sql)
        
        # Affichage
        print("✅ Query generated:")
        print(generated_sql)
        
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        import traceback
        traceback.print_exc()
