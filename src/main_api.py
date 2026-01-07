import os
import time
from dotenv import load_dotenv
from datetime import datetime

from infra.api.newsAPIclient import NewsApiClient
from resources.manipulaRelatorio import criarRelatorio
from resources.logger import get_logger

load_dotenv()

logger = get_logger(__name__)

API_KEY = os.getenv("NEWS_API_KEY")

if not API_KEY:
    raise RuntimeError("Variável de ambiente NEWS_API_KEY não definida")

start = time.time()
logger.info("Processo via API iniciado")

timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
filename = f"coleta_noticias_{timestamp}.csv"

client = NewsApiClient(API_KEY)
news = client.collect(limit=5)

criarRelatorio.save(filename, news)

logger.info(f"Tempo total: {time.time() - start:.2f}s")
logger.info("Processo finalizado com sucesso")
