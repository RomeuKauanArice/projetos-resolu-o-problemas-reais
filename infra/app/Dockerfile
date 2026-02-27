FROM python:3.11-slim

WORKDIR /app

# Instala pacotes do sistema (cron, bash, etc)
RUN apt-get update && apt-get install -y --no-install-recommends cron bash ca-certificates tzdata \
    && rm -rf /var/lib/apt/lists/*

# Copia e instala dependências Python
COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt
RUN apt-get update && apt-get install -y --no-install-recommends cron bash ca-certificates tzdata procps \
    && rm -rf /var/lib/apt/lists/*

# Copia entrypoint e crontab
COPY infra/app/entrypoint.sh /usr/local/bin/entrypoint.sh
RUN chmod +x /usr/local/bin/entrypoint.sh

COPY infra/app/crontab /etc/cron.d/supplychain-cron
RUN chmod 0644 /etc/cron.d/supplychain-cron

COPY infra/app/run_pipeline.sh /app/run_pipeline.sh
RUN chmod +x /app/run_pipeline.sh


# Cria arquivo de log para cron
RUN touch /var/log/cron_pipeline.log

ENTRYPOINT ["/usr/local/bin/entrypoint.sh"]
