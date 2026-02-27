import psycopg2
import os
from dotenv import load_dotenv

# Carrega as variáveis de ambiente definidas no arquivo config/.env
load_dotenv("config/.env")

def get_connection():
    """
    Cria e retorna uma conexão com o banco de dados PostgreSQL usando psycopg2.
    As configurações de conexão são obtidas das variáveis de ambiente carregadas do .env.
    """
    return psycopg2.connect(
        host=os.getenv("DB_HOST"),       # Endereço do servidor do banco (ex: localhost, IP, nome do container)
        database=os.getenv("DB_NAME"),   # Nome do banco de dados a ser acessado
        user=os.getenv("DB_USER"),       # Usuário do banco
        password=os.getenv("DB_PASSWORD")# Senha do usuário
    )
