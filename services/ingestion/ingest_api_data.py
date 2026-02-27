import requests
import psycopg2
import pandas as pd

# 1. Coleta dados de API pública (simulando operação logística)
url = "https://jsonplaceholder.typicode.com/posts"
response = requests.get(url)
data = response.json()

# Converte os dados JSON para um DataFrame do pandas para manipulação mais fácil
df = pd.DataFrame(data)

print("Dados coletados:", df.shape)  # Exibe o número de linhas e colunas coletadas

# 2. Conectar ao Postgres
conn = psycopg2.connect(
    host="postgres",          # Host do banco (provavelmente o nome do container no Docker Compose)
    database="supplychain",   # Nome do banco de dados
    user="admin",             # Usuário do banco
    password="admin"          # Senha do banco
)

cursor = conn.cursor()

# 3. Criar tabela inicial para armazenar os dados da API
cursor.execute("""
CREATE TABLE IF NOT EXISTS raw_api_data (
    user_id INT,
    id INT PRIMARY KEY,
    title TEXT,
    body TEXT
)
""")

conn.commit()  # Confirma a criação da tabela no banco

# 4. Inserir dados no banco, linha a linha
for _, row in df.iterrows():
    cursor.execute("""
    INSERT INTO raw_api_data (user_id, id, title, body)
    VALUES (%s, %s, %s, %s)
    ON CONFLICT (id) DO NOTHING
    """, (row['userId'], row['id'], row['title'], row['body']))

conn.commit()  # Confirma as inserções

print("Dados inseridos com sucesso!")

# Fecha cursor e conexão para liberar recursos
cursor.close()
conn.close()
