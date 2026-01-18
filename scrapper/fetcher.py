import requests
from config import TIMEOUT

def fetch_page(url: str) -> str:
    try:
        response = requests.get(url, timeout=TIMEOUT)
        response.raise_for_status()
        print("Data successfully fetched!")
        return response.text
    except requests.exceptions.RequestException as exc:
        raise RuntimeError(f"Failed to fetch URL: {url}") from exc
