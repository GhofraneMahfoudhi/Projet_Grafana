import subprocess
import os

def install_requirements():
    sql_venv_python = r"..\agents\SQL-Generator-Agent\.venv\Scripts\python.exe"
    subprocess.run([
        sql_venv_python,
        "-m", "pip", "install", "-r",
        "../agents/SQL-Generator-Agent/requirements.txt"
    ], check=True)

   
    dash_venv_python = r"..\generators\Grafana-Dashboard-Generator\.venv\Scripts\python.exe"
    subprocess.run([
        dash_venv_python,
        "-m", "pip", "install", "-r",
        "../generators/Grafana-Dashboard-Generator/requirements.txt"
    ], check=True)


def run_sql_generator():
    sql_venv_python = r"..\agents\SQL-Generator-Agent\.venv\Scripts\python.exe"
    subprocess.run([
        sql_venv_python,
        "../agents/SQL-Generator-Agent/main.py"
    ], check=True)

def run_datasource_selector():
    dash_venv_python = r"..\generators\Grafana-Dashboard-Generator\.venv\Scripts\python.exe"
    subprocess.run([
        dash_venv_python,
        "../generators/Grafana-Dashboard-Generator/Grafana_Dashboard/Data_Source_Grafana.py"
    ], check=True)

def run_dashboard_generator():
    dash_venv_python = r"..\generators\Grafana-Dashboard-Generator\.venv\Scripts\python.exe"
    subprocess.run([
        dash_venv_python,
        "../generators/Grafana-Dashboard-Generator/Grafana_Dashboard/dashboard_generator.py"
    ], check=True)

if __name__ == "__main__":
    install_requirements()
    run_sql_generator()
    run_datasource_selector()
    run_dashboard_generator()