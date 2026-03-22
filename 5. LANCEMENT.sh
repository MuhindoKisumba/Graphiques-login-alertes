# API
uvicorn api_secure:app --host 0.0.0.0 --port 8000

# Collecte auto
watch -n 60 sudo pwsh collector.ps1

# Alertes (cron)
python3 alerts.py

# Dashboard
xdg-open dashboard.html
