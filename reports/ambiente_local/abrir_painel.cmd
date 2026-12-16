@echo off
rem Abre de novo o painel, o MLflow e o sincronizador depois de reiniciar o PC.
rem O painel aceita a rede de casa (porta 8502, para o celular no Wi-Fi); o MLflow fica só neste PC (127.0.0.1).
rem Não religa as rodadas: essas retomam do ponto salvo rodando de novo o comando de cada uma.
rem Clique duas vezes neste arquivo ou rode da raiz do repositório: reports\ambiente_local\abrir_painel.cmd
cd /d "%~dp0\..\.."
set PYTHONUTF8=1
set MLFLOW_DISABLE_TELEMETRY=true
set MLFLOW_DISABLE_AGENT_HINT=1
set RAIZ=%CD:\=/%
start "MLflow" /min cmd /c ".venv\Scripts\python.exe -m mlflow server --host 127.0.0.1 --port 5000 --backend-store-uri sqlite:///%RAIZ%/reports/ambiente_local/mlflow/mlflow.db --default-artifact-root file:///%RAIZ%/reports/ambiente_local/mlflow/artefatos >> reports\ambiente_local\mlflow\servidor.log 2>&1"
start "Sincronizador" /min cmd /c ".venv\Scripts\python.exe -u -W ignore reports\ambiente_local\sincronizar_mlflow.py >> reports\ambiente_local\sincronizar.log 2>&1"
start "Painel" /min cmd /c ".venv\Scripts\python.exe -m streamlit run reports\ambiente_local\painel.py --server.address 0.0.0.0 --server.port 8502 --server.headless true --browser.gatherUsageStats false >> reports\ambiente_local\painel.log 2>&1"
timeout /t 10 /nobreak >nul
start "" http://127.0.0.1:8502
