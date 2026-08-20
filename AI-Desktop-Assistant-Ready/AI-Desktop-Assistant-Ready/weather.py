from bs4 import BeautifulSoup
import requests


CITY = "Haridwar"


def weather(city: str = CITY) -> str:
    url = f"https://www.google.com/search?q=weather+{city}"
    headers = {"User-Agent": "Mozilla/5.0"}
    response = requests.get(url, headers=headers, timeout=10)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    temp = soup.select_one("span#wob_tm")
    unit = soup.select_one("div.vk_bk.wob-unit span")
    desc = soup.select_one("span#wob_dc")

    if not all([temp, unit, desc]):
        raise RuntimeError("Could not read the current weather from Google.")

    return f"{temp.get_text(strip=True)} {unit.get_text(strip=True)} {desc.get_text(strip=True)}"
