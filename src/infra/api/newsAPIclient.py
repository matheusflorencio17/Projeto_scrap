import requests
from domain.models.news import News
from resources.logger import get_logger

logger = get_logger(__name__)


class NewsApiClient:
    URL = "https://newsapi.org/v2/everything"

    def __init__(self, api_key: str):
        self.api_key = api_key

    def collect(self, query="brasil", limit=5):
        logger.info("Iniciando coleta via NewsAPI")

        response = requests.get(
            self.URL,
            params={
                "q": query,
                "language": "pt",
                "pageSize": limit,
                "apiKey": self.api_key
            },
            timeout=10
        )

        response.raise_for_status()
        data = response.json()

        news_list = [
            News(
                source="NewsAPI",
                title=item["title"],
                url=item["url"]
            )
            for item in data.get("articles", [])
        ]

        logger.info(f"{len(news_list)} notícias coletadas")
        return news_list
