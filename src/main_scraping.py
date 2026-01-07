from infra.scraping.g1Scraper import G1Scraper
from resources.manipulaRelatorio import criarRelatorio
from resources.logger import get_logger
import time
from datetime import datetime

logger = get_logger(__name__)

# background ou visual
# ALTERE APENAS A LINHA ABAIXO
MODE = "background"  

# indico processamento para fins de produção em background, possuindo uma melhor performance e caso necessário algum ajuste utilizar visual para realização de debug.

start = time.time()
logger.info("Processo iniciado")

timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
filename = f"coleta_noticias_{timestamp}.csv"

scraper = G1Scraper(
    mode=MODE,
    headless=False 
)

news = scraper.collect(limit=5)
criarRelatorio.save(filename, news)

logger.info(f"Tempo total: {time.time() - start:.2f}s")
