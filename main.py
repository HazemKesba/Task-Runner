from apscheduler.schedulers.blocking import BlockingScheduler
import logging
from datetime import date
from fetcher import get_data
from data_processor import data_processor as dp
from datasheet import send_to_airtable as airtbl
from notification_handler import send_to_gmail as gmail
from settings import Settings
from retry import retry


settings = Settings()

logging.basicConfig(
    filename=f'{date.today()}.log',
    format='{asctime} - {levelname}: {message}',
    style='{',
    datefmt='%Y-%m-%d %H:%M',
    level=logging.DEBUG
)

scheduler = BlockingScheduler()

def workflow():
    try:
        data = retry(lambda: get_data(settings.URL), 'API fetch')
        if data:
            df = dp(data)
            settings.ENABLE_AIRTABLE and airtbl(df[df['availabilityStatus'] == 'In Stock'])
            settings.ENABLE_GMAIL and gmail(df[df['availabilityStatus'] == 'Low Stock'])
    except Exception:
        logging.exception('Workflow crashed.')
    
scheduler.add_job(
    workflow, 
    'interval', 
    weeks=settings.INTERVAL_WEEKS, 
    days=settings.INTERVAL_DAYS, 
    hours=settings.INTERVAL_HOURS, 
    minutes=settings.INTERVAL_MINUTES, 
    seconds=settings.INTERVAL_SECONDS
)
scheduler.start()