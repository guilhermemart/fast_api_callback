# fast_api_callback
A production-ready FastAPI service template with tests, Docker, CI, and clean architecture.  
Send a log/text to an end point and it prints it on screen for you.  

## Setup

### Criar ambiente virtual (venv)

**Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**Windows (CMD):**
```cmd
python -m venv venv
venv\Scripts\activate.bat
```

**Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

## How to run
1. Install the dependencies
```bash
pip install -r requirements.txt
```
2. Run the server
```bash
uvicorn app.main:app --reload
```
3. Send a log/text to the server
```bash
curl -X POST "http://localhost:8000/log" \
  -H "Content-Type: application/json" \
  -d '{
    "log": "Erro ao conectar ao banco de dados",
    "timestamp": "2024-01-15T10:30:00",
    "source": "database_service"
  }'
```

Ou usando PowerShell:
```powershell
curl -Method POST -Uri "http://localhost:8000/log" `
  -Headers @{"Content-Type"="application/json"} `
  -Body '{"log":"Erro ao conectar ao banco de dados","timestamp":"2024-01-15T10:30:00","source":"database_service"}'
```

## Expected Output
'''
{
  "status": "received",
  "log": "Erro ao conectar ao banco de dados",
  "source": "database_service",
  "timestamp": "2024-01-15T10:30:00"
}
'''