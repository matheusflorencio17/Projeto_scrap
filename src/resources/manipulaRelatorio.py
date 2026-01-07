import csv
from domain.models.news import News
from resources.logger import get_logger

logger = get_logger(__name__)

class criarRelatorio:

    @staticmethod
    def save(filename: str, news_list: list[News]):
        logger.info(f"Gerando CSV: {filename}")

        with open(filename, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["Fonte", "Título", "URL"])

            for news in news_list:
                writer.writerow([news.source, news.title, news.url])

        logger.info("CSV gerado com sucesso")
