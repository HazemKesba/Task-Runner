# Task Runner

A configuration-driven, fault-tolerant, modular automation pipeline using exponential backoff retry system and APScheduler to periodically fetch data from the DummyJSON API, process the data, save it via Airtable and notify the user via Gmail.

## Features

- Schedules the tasks to run periodically.
- Extracts products from retrieved data.
- Processes products using pandas to create new fields and delete irrelevant ones.
- Saves in-stock products in Airtable with batching requests.
- Notifies the user via Gmail about low-stock products.
- Tokens are validated and refreshed automatically after the user logs in manually once.
- A retry system implemented to maintain a fault-tolerant workflow.
- User can control workflow's basic settings via configuration files (i.e. config.json).
- Logging system to allow observing each task's state.

## Architecture

Scheduler &rarr; Fetch data &rarr; Process data &rarr; Save in-stock products in Airtable &rarr; Send low-stock products on Gmail

## Project Structure

`main.py`<br>
`fetcher.py`<br>
`data_processor.py`<br>
`datasheet.py`<br>
`notification_handler.py`<br>
`retry.py`<br>
`settings.py`<br>
`.env`<br>
`config.json`<br>
`credentials.json`<br>
`token.json` (after first run)

## Setup and Configuration

- Environment variables in `.env`:
    1. BASE_ID: the id of user's base in Airtable.
    2. TABLE_ID: the id of user's table in Airtable.
    3. AIRTABLE_TOKEN: PAT token to the table with prior TABLE_ID, needs write permission.
- `credentials.json`:
    - Obtained via Google Cloud docs, needs access to Gmail API only.
- `config.json` structure:

```
{
    "interval": {
        "weeks": 0,
        "days": 3,
        "hours": 0,
        "minutes": 0,
        "seconds": 0
    },
    "api-url": "https://dummyjson.com/products",
    "timeout": 10,
    "email": {
        "To": "example1@gmail.com",
        "From": "youremail@gmail.com",
        "Subject": "Low Stock"
    },
    "enable-airtable": true,
    "enable-gmail": true,
    "retries-count": 3,
    "retry-interval": 2
}
```

### Note:

`.env` , `credentials.json` and `token.json` are gitignored for security reasons.

## How to run (python v3.9+)

1. Install dependencies from `requirements.txt` . (It may include extra dependencies.)
2. Create `.env` and add environment variables mentioned in _Setup and Configuration_ section.
3. Create `credentials.json` then, insert your Google Cloud credentials.
4. Edit `config.json` to fit your preferences or create a new configuration file with a similar structure to `config.json` in _Setup and Configuration_ section. (optional)
5. Run `main.py`.

## Fault Tolerance Implementation

Retry system wraps 3 operations:

- Fetching from the API.
- Sending to Airtable.
- Sending to Gmail.

Exponential backoff is implemented as follows:
(interval \* (2^attempt)) where interval is provided through `RETRY_INTERVAL` from `config.json` (check _Setup and Configuration_ section for more info.) and `attempt` is the current retry index starting from 0.

**WARNING:** Tokens are validated and refreshed automatically, but if any errors caused while refreshing old token or `token.json` is corrupted or not found, the user will need to login manually once again.

## External libraries

All of the necessary libraries can be found in `requirements.txt`.

###

It includes (but not limited to):

- APScheduler
- requests
- Google API Client
- pandas
- dotenv
