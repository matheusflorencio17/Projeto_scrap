import time
import os
import requests
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import (WebDriverException, TimeoutException)
from dotenv import load_dotenv

from domain.models.news import News
from resources.logger import get_logger

load_dotenv()

CHROMEDRIVER_PATH = os.getenv("CHROMEDRIVER_PATH")

if not CHROMEDRIVER_PATH:
    raise RuntimeError("CHROMEDRIVER_PATH não definido no .env")

logger = get_logger(__name__)


class G1Scraper:
    URL = "https://g1.globo.com"

    def __init__(self, mode: str = "background", headless: bool = False, fallback: bool = True):
        """
        mode:
            - background
            - visual
        fallback:
            - True  -> tentativa de método alternativo
            - False -> falha imediata
        """
        self.mode = mode
        self.headless = headless
        self.fallback = fallback

    def collect(self, limit: int = 5) -> list[News]:
        logger.info(
            f"Iniciando scraping G1 | modo={self.mode} | fallback={self.fallback}"
        )

        try:
            if self.mode == "visual":
                return self._collect_with_selenium(limit)
            return self._collect_with_bs(limit)

        except Exception as exc:
            logger.error("Erro no método principal", exc_info=exc)

            if self.fallback:
                logger.warning("Executando fallback automático")
                return self._fallback(limit, exc)

            raise

    def _fallback(self, limit: int, original_exc: Exception) -> list[News]:
        try:
            if self.mode == "visual":
                logger.info("Fallback: Selenium → BeautifulSoup")
                return self._collect_with_bs(limit)

            logger.info("Fallback: BeautifulSoup → Selenium")
            return self._collect_with_selenium(limit)

        except Exception as exc:
            logger.critical(
                "Fallback falhou. Erro original e fallback.",
                exc_info=True
            )
            raise RuntimeError("Falha total no scraping") from exc

    def _collect_with_bs(self, limit: int) -> list[News]:
        logger.info("Coleta em background")

        try:
            response = requests.get(
                self.URL,
                headers={"User-Agent": "Mozilla/5.0"},
                timeout=10
            )
            response.raise_for_status()

        except requests.RequestException as exc:
            logger.error("Erro ao acessar G1 via HTTP", exc_info=exc)
            raise

        soup = BeautifulSoup(response.text, "html.parser")
        articles = soup.select("a.feed-post-link")[:limit]

        if not articles:
            logger.warning("Nenhuma notícia encontrada (layout pode ter mudado)")
            raise ValueError("Layout inesperado do G1")

        news_list = [
            News(
                source="G1",
                title=a.text.strip(),
                url=a["href"]
            )
            for a in articles
        ]

        logger.info(f"{len(news_list)} notícias coletadas")
        return news_list

    def _collect_with_selenium(self, limit: int) -> list[News]:
        logger.info("Coleta visual")
        logger.info(f"ChromeDriver: {CHROMEDRIVER_PATH}")

        options = Options()
        if self.headless:
            options.add_argument("--headless=new")

        options.add_argument("--start-maximized")
        options.add_argument("--disable-blink-features=AutomationControlled")
        options.add_argument("--log-level=3")
        options.add_experimental_option("excludeSwitches", ["enable-logging"])

        service = Service(CHROMEDRIVER_PATH)

        try:
            driver = webdriver.Chrome(service=service, options=options)
        except WebDriverException as exc:
            logger.error("Falha ao iniciar ChromeDriver", exc_info=exc)
            raise

        try:
            driver.set_page_load_timeout(15)
            driver.get(self.URL)
            time.sleep(3)

            if "g1" not in driver.title.lower():
                logger.warning(f"Título inesperado: {driver.title}")
                raise TimeoutException("Página não carregou corretamente")

            elements = driver.find_elements(By.CSS_SELECTOR, "a.feed-post-link")[:limit]

            if not elements:
                logger.warning("Nenhuma notícia encontrada no Selenium")
                raise ValueError("Layout inesperado do G1")

            news_list = [
                News(
                    source="G1",
                    title=e.text.strip(),
                    url=e.get_attribute("href")
                )
                for e in elements
            ]

            logger.info(f"{len(news_list)} notícias coletadas")
            return news_list

        finally:
            driver.quit()
            logger.info("Navegador encerrado")
