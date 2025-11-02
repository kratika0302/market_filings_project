import requests
from bs4 import BeautifulSoup

SEC_HEADERS = {
    "User-Agent": "MarketFilingsApp/1.0 (your_email@example.com)",
    "Accept-Encoding": "gzip, deflate",
    "Host": "www.sec.gov"
}

SEC_FEED_URL = "https://www.sec.gov/cgi-bin/browse-edgar?action=getcurrent&output=atom&count=10"

def fetch_recent_sec_filings():
    """Fetch recent filings from SEC Atom feed"""
    response = requests.get(SEC_FEED_URL, headers=SEC_HEADERS)

    print("HTTP Status:", response.status_code)  # Debug

    if response.status_code != 200:
        return []

    soup = BeautifulSoup(response.content, "lxml-xml")
    entries = soup.find_all(["entry", "item"])

    filings = []
    for entry in entries[:10]:
        title = entry.find("title").text if entry.find("title") else "No title"
        link_tag = entry.find("link")
        link = link_tag["href"] if link_tag and link_tag.has_attr("href") else "No link"
        filings.append({"title": title, "link": link})

    return filings
