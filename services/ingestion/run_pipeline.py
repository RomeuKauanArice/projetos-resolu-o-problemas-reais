import time
from datetime import datetime
import psycopg2
from services.ingestion.pipeline import run_ingestion

MAX_RETRIES = 3

def execute_pipeline():
    """
    Função que executa o pipeline completo com controle de tentativas (retries),
    registro detalhado da execução no banco de dados e monitoramento de status.
    """

    # 1. Abre conexão com o banco Postgres
    conn = psycopg2.connect(
        host="postgres",
        database="supplychain",
        user="admin",
        password="admin"
    )
    cursor = conn.cursor()

    start_time = datetime.now()

    # 2. Insere um registro inicial na tabela pipeline_runs com status "running" e timestamp de início
    cursor.execute("""
        INSERT INTO pipeline_runs (status, start_time)
        VALUES (%s, %s)
        RETURNING id;
    """, ("running", start_time))

    run_id = cursor.fetchone()[0]  # Captura o ID do registro criado
    conn.commit()

    status = "failed"
    error_message = None

    # 3. Loop de tentativas para executar o pipeline com retries
    for attempt in range(MAX_RETRIES):
        try:
            print(f"Tentativa {attempt + 1}")
            run_ingestion()  # Chama a função principal do pipeline de ingestão
            status = "success"
            break  # Sai do loop se sucesso

        except Exception as e:
            print(f"Erro na tentativa {attempt + 1}: {e}")
            error_message = str(e)
            time.sleep(2)  # Espera 2 segundos antes de tentar novamente

    end_time = datetime.now()
    duration = (end_time - start_time).total_seconds()

    if status != "success":
        status = "failed"

    # 4. Atualiza o registro da execução com status final, mensagem de erro, tempo de fim e duração
    cursor.execute("""
        UPDATE pipeline_runs
        SET status = %s,
            error_message = %s,
            end_time = %s,
            duration_seconds = %s
        WHERE id = %s;
    """, (status, error_message, end_time, duration, run_id))

    conn.commit()
    cursor.close()
    conn.close()

if __name__ == "__main__":
    execute_pipeline()
