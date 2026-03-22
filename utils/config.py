import os
from dotenv import load_dotenv


load_dotenv()   # .env file read karta hai aur saari values environment mein load karta hai

# Sauce Demo
SAUCE_BASE_URL = os.getenv("SAUCE_BASE_URL", "https://www.saucedemo.com")
SAUCE_VALID_USER = os.getenv("SAUCE_VALID_USER", "standard_user")
SAUCE_LOCKED_USER = os.getenv("SAUCE_LOCKED_USER", "locked_out_user")
SAUCE_PASSWORD = os.getenv("SAUCE_PASSWORD", "secret_sauce")

# Reqres API
API_BASE_URL = os.getenv("API_BASE_URL", "https://reqres.in/api")