from services.ingestion.db_connection import get_connection
from datetime import datetime

def create_run_log():
    """
    Cria a tabela pipeline_runs se não existir.
    Essa tabela registra as execuções dos pipelines, com nome e timestamp.
    """
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS pipeline_runs (
        id SERIAL PRIMARY KEY,
        pipeline_name TEXT,
        run_timestamp TIMESTAMP
    )
    """)

    conn.commit()
    cursor.close()
    conn.close()

def register_run(pipeline_name):
    """
    Registra uma nova execução do pipeline na tabela pipeline_runs,
    inserindo o nome do pipeline e o timestamp atual (UTC).
    """
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO pipeline_runs (pipeline_name, run_timestamp)
    VALUES (%s, %s)
    """, (pipeline_name, datetime.utcnow()))

    conn.commit()
    cursor.close()
    conn.close()

def get_last_run(pipeline_name):
    """
    Retorna o timestamp da última execução registrada para o pipeline dado.
    Se não houver execuções anteriores, retorna None.
    """
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT MAX(run_timestamp)
        FROM pipeline_runs
        WHERE pipeline_name = %s
    """, (pipeline_name,))

    result = cursor.fetchone()

    cursor.close()
    conn.close()

    return result[0]

def update_run_status(pipeline_name, status, error_message=None):
    """
    Atualiza o status e a mensagem de erro (se houver) da última execução do pipeline.
    O status pode ser, por exemplo, 'success' ou 'failed'.
    """
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE pipeline_runs
        SET status = %s,
            error_message = %s
        WHERE id = (
            SELECT MAX(id)
            FROM pipeline_runs
            WHERE pipeline_name = %s
        )
    """, (status, error_message, pipeline_name))

    conn.commit()
    cursor.close()
    conn.close()
