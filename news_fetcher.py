import requests
from bs4 import BeautifulSoup


def fetch_bbc():

    url = "https://www.bbc.com/news"

    response = requests.get(url)

    soup = BeautifulSoup(response.text, "html.parser")

    headlines = []

    for h in soup.find_all("h2")[:10]:

        title = h.get_text(strip=True)

        if title:
            headlines.append({
                "source": "BBC",
                "headline": title
            })

    return headlines


def fetch_news24():

    url = "https://www.news24.com"

    response = requests.get(url)

    soup = BeautifulSoup(response.text, "html.parser")

    headlines = []

    for h in soup.find_all("a"):

        title = h.get_text(strip=True)

        if len(title) > 40:  
            headlines.append({
                "source": "News24",
                "headline": title
            })

    return headlines[:10]


def fetch_all():

    news = []

    news.extend(fetch_bbc())
    news.extend(fetch_news24())

    return news