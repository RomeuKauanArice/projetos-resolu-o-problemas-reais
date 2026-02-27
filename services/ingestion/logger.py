import logging

# Configura o sistema de logging básico com nível INFO e formato personalizado
logging.basicConfig(
    level=logging.INFO,  # Define o nível mínimo de logs que serão exibidos (INFO e acima)
    format="%(asctime)s - %(levelname)s - %(message)s"  # Formato da mensagem de log: timestamp, nível e mensagem
)

def get_logger():
    """
    Retorna um logger nomeado 'pipeline_logger' para ser usado em todo o pipeline.
    Isso permite centralizar o controle de logs e facilitar a manutenção.
    """
    return logging.getLogger("pipeline_logger")
