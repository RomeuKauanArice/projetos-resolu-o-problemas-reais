#!/bin/bash

# Carrega variáveis do .env
export $(cat /app/config/.env | xargs)

# Executa o pipeline Python
PYTHONPATH=/app /usr/local/bin/python -m services.ingestion.run_pipeline >> /var/log/cron_pipeline.log 2>&1
