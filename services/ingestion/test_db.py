import psycopg2

# Estabelece conexão com o banco de dados Postgres
conn = psycopg2.connect(
    host="postgres",       # Host do banco (nome do container no Docker Compose)
    database="supplychain",# Nome do banco de dados
    user="admin",          # Usuário do banco
    password="admin"       # Senha do banco
)

print("Conectado com sucesso!")  # Mensagem para confirmar conexão bem-sucedida

conn.close()  # Fecha a conexão para liberar recursos
