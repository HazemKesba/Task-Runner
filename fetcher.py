import requests
import logging
from settings import Settings

settings = Settings()

def get_data(url):
    res = requests.get(url, timeout=settings.TIMEOUT)
    res.raise_for_status()
    logging.info("Data fetched from API successfully.")
    return res.json()['products']
