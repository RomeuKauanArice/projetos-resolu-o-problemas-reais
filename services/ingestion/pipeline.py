import requests
import pandas as pd
import time

from services.ingestion.run_control import (
    create_run_log,
    register_run,
    update_run_status,
    get_last_run
)
from services.ingestion.db_connection import get_connection
from services.ingestion.logger import get_logger

logger = get_logger()

def run_ingestion():
    """
    Função principal que executa o pipeline de ingestão de dados da API.
    Implementa tentativas com retries, logging e controle de execução.
    """

    # Cria um log de execução e registra o início da execução do pipeline
    create_run_log()
    register_run("api_ingestion_pipeline")

    retries = 3  # Número máximo de tentativas em caso de falha
    delay = 5    # Tempo em segundos para aguardar entre tentativas

    for attempt in range(retries):
        try:
            logger.info(f"Tentativa {attempt+1} de ingestão")

            # 1. Coleta dados da API pública
            url = "https://jsonplaceholder.typicode.com/posts"
            response = requests.get(url)
            data = response.json()

            # 2. Converte os dados para DataFrame pandas
            df = pd.DataFrame(data)
            logger.info(f"Dados coletados: {df.shape}")

            # 3. Verifica a última execução registrada para ingestão incremental
            last_run = get_last_run("api_ingestion_pipeline")
            logger.info(f"Última execução registrada: {last_run}")

            if last_run:
                logger.info("Executando ingestão incremental")
                # Exemplo simples de filtro incremental: pega apenas ids maiores que 50
                df = df[df['id'] > 50]

            # 4. Conecta ao banco de dados
            conn = get_connection()
            cursor = conn.cursor()

            # 5. Cria tabela raw_api_data se não existir, com coluna para timestamp da ingestão
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS raw_api_data (
                user_id INT,
                id INT PRIMARY KEY,
                title TEXT,
                body TEXT,
                ingestion_timestamp TIMESTAMP
            )
            """)
            conn.commit()

            # 6. Insere os dados no banco, ignorando duplicatas pela chave primária
            for _, row in df.iterrows():
                cursor.execute("""
                INSERT INTO raw_api_data (
                    user_id, id, title, body, ingestion_timestamp
                )
                VALUES (%s, %s, %s, %s, NOW())
                ON CONFLICT (id) DO NOTHING
                """, (
                    row['userId'],
                    row['id'],
                    row['title'],
                    row['body']
                ))

            conn.commit()

            # 7. Atualiza status da execução para sucesso
            update_run_status("api_ingestion_pipeline", "success")
            logger.info("Ingestão finalizada com sucesso")

            # Fecha cursor e conexão
            cursor.close()
            conn.close()

            break  # Sai do loop após sucesso

        except Exception as e:
            logger.error(f"Erro na ingestão: {e}")

            if attempt < retries - 1:
                logger.info(f"Tentando novamente em {delay}s...")
                time.sleep(delay)
            else:
                # Atualiza status para falha após última tentativa
                update_run_status(
                    "api_ingestion_pipeline",
                    "failed",
                    str(e)
                )
                raise
