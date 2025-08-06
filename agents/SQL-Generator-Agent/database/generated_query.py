import os
def save_generated_query(query: str, path="C:/Users/LENOVO/Desktop/Stage_KPIT/Projet_Grafana/data/generated_query.sql") -> None:
    dir_path = os.path.dirname(path)
    os.makedirs(dir_path, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(query)