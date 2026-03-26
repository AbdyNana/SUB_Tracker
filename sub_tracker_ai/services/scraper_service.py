import requests
from bs4 import BeautifulSoup
import re
import logging

logger = logging.getLogger(__name__)

# Pattern captures variations of +996 555 123 456 or 0555123456
PHONE_REGEX = re.compile(r'(\+?996|0)[\s\-]*(\d{3})[\s\-]*(\d{2})[\s\-]*(\d{2})[\s\-]*(\d{2})')

def search_phone_number(query: str) -> str | None:
    """
    Search DuckDuckGo HTML for a generic phone number from Kyrgyzstan.
    Returns numeric string '996...' or None.
    """
    if not query:
        return None
        
    try:
        search_query = f"{query} Бишкек телефон"
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        }
        url = "https://html.duckduckgo.com/html/"
        # DuckDuckGo HTML uses POST requests
        response = requests.post(url, data={'q': search_query}, headers=headers, timeout=5)
        
        if response.status_code == 200:
            soup = BeautifulSoup(response.text, 'html.parser')
            text_content = soup.get_text()
            
            match = PHONE_REGEX.search(text_content)
            if match:
                code = match.group(2)
                part1 = match.group(3)
                part2 = match.group(4)
                part3 = match.group(5)
                return f"996{code}{part1}{part2}{part3}"
                
        return None
    except Exception as e:
        logger.error(f"Scraper error for query {query}: {e}")
        return None
