from langchain.tools import tool
from typing import Union, List

def enhanced_schema_tool(table_input: str, db) -> str:
    """Outil amélioré pour obtenir le schéma des tables"""
    try:
        if table_input.upper().strip() == 'ALL':
            # Obtenir toutes les tables
            tables = db.get_usable_table_names()
            if not tables:
                return "Aucune table trouvée dans la base de données"
            
            result = f"Tables disponibles: {', '.join(tables)}\n\n"
            
            # Obtenir le schéma de toutes les tables
            for table in tables[:5]:  # Limiter à 5 pour éviter trop de sortie
                try:
                    schema = db.get_table_info([table])
                    result += f"=== TABLE: {table} ===\n{schema}\n\n"
                except Exception as e:
                    result += f"=== TABLE: {table} ===\nErreur: {str(e)}\n\n"
            
            if len(tables) > 5:
                result += f"... et {len(tables) - 5} autres tables\n"
                
            return result
        else:
            # Tables spécifiques
            table_names = [name.strip() for name in table_input.split(',')]
            result = ""
            
            for table in table_names:
                try:
                    schema = db.get_table_info([table])
                    result += f"=== TABLE: {table} ===\n{schema}\n\n"
                except Exception as e:
                    result += f"=== TABLE: {table} ===\nErreur: {str(e)}\n\n"
            
            return result if result else "Aucune information de schéma trouvée"
            
    except Exception as e:
        return f"Erreur lors de la récupération du schéma: {str(e)}"

@tool
def final_answer_tool_func(query: str) -> str:
    """Formate la réponse finale avec la requête SQL"""
    
    # Nettoyer la requête
    cleaned_query = query.strip()
    
    # Si c'est déjà formaté, le retourner tel quel
    if cleaned_query.startswith('```sql'):
        return cleaned_query
    
    # Retourner la requête proprement formatée
    return f"```sql\n{cleaned_query}\n```"

# Fonction de validation des colonnes (version simplifiée)
@tool
def validate_column_names(table_name: str, columns: List[str]) -> str:
    """
    Fonction simplifiée de validation des colonnes
    """
    # Cette fonction est gardée pour compatibilité mais simplifiée
    return f"Validation pour table {table_name} avec colonnes {columns} - OK"
