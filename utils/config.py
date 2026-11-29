import os

BASE_URL = os.getenv("AE_BASE_URL", "https://www.automationexercise.com").rstrip("/")

URL_PROD = f"{BASE_URL}/"

LOGIN_URL = f"{BASE_URL}/login"

PRODUCTS_URL = f"{BASE_URL}/products"

DEFAULT_TIMEOUT = 15000

VIEWPORT = {"width": 1366, "height": 768}
