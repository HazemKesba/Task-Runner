from dotenv import load_dotenv
import os
import json

class Settings():

    def __init__(self, config_path='config.json'):

        load_dotenv()

        with open(config_path) as f_obj:
            config = json.load(f_obj)

        self.BASE_ID = os.getenv('BASE_ID')
        self.TABLE_ID = os.getenv('TABLE_ID')
        self.AIRTABLE_TOKEN = os.getenv('AIRTABLE_TOKEN')

        self.INTERVAL_WEEKS = config['interval']['weeks']
        self.INTERVAL_DAYS = config['interval']['days']
        self.INTERVAL_HOURS = config['interval']['hours']
        self.INTERVAL_MINUTES = config['interval']['minutes']
        self.INTERVAL_SECONDS = config['interval']['seconds']

        self.URL = config['api-url']
        self.TIMEOUT = config['timeout']

        self.TO_EMAIL = config['email']['To']
        self.FROM_EMAIL = config['email']['From']
        self.SUBJECT = config['email']['Subject']

        self.ENABLE_AIRTABLE = config['enable-airtable']
        self.ENABLE_GMAIL = config['enable-gmail']

        self.RETRIES_COUNT = config['retries-count']
        self.RETRY_INTERVAL = config['retry-interval']