#!/usr/bin/env bash
set -euo pipefail

cd /app

echo "[entrypoint] Starting cron service..."
service cron start

echo "[entrypoint] Current crontab:"
crontab -l || true

# Mantém o container ativo e exibe logs do cron
tail -F /var/log/cron_pipeline.log