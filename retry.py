import logging
import time
from settings import Settings


settings = Settings()
COUNT = settings.RETRIES_COUNT
INTERVAL = settings.RETRY_INTERVAL

def retry(operation, name):
    for attempt in range(COUNT):
        try:
            return operation()
        except Exception as e:
            logging.warning(f'Attempt {attempt+1} failed: {e}')

            if attempt == COUNT-1:
                logging.error(f'{name} failed permanently.')
                raise
            time.sleep(INTERVAL * (2 ** attempt))