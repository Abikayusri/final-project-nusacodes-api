import os

from dotenv import load_dotenv

load_dotenv()

BASE_URL = "https://airportgap.com/api"
AG_EMAIL = os.environ["AG_EMAIL"]
AG_PASSWORD = os.environ["AG_PASSWORD"]
AG_TOKEN = os.environ["AG_TOKEN"]
