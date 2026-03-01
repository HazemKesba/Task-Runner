import requests
import logging
import math
from settings import Settings
from retry import retry

settings = Settings()

def send_to_airtable(df):
    rows = df.to_dict(orient='records')
    batches = math.ceil(len(rows) / 10)

    session = requests.sessions.Session()
    airtbl_url = f"https://api.airtable.com/v0/{settings.BASE_ID}/{settings.TABLE_ID}"
    headers = {
                "Content-Type" : "application/json",
                "Authorization" : f"Bearer {settings.AIRTABLE_TOKEN}"
            }
    for batch in range(0, batches):
        payload = {
                "records" : [{"fields" : row} for row in rows[batch * 10 : min((batch+1)*10, len(rows))]]
            }
        retry(lambda: session.post(url=airtbl_url, 
                                   headers=headers, 
                                   json=payload, 
                                   timeout=settings.TIMEOUT)
                                   .raise_for_status(), f'Airtable batch #{batch+1}')
        logging.info(f'Batch #{batch+1} was sent to Airtable successfully.')