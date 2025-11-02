from bs4 import BeautifulSoup
import requests


def fetch_recent_india_filings():
    from selenium import webdriver
    from selenium.webdriver.chrome.options import Options
    from selenium.webdriver.common.by import By
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC

    url = "https://www.sebi.gov.in/sebiweb/home/HomeAction.do?doListing=yes&sid=3"

    options = Options()
    options.headless = True
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    driver = webdriver.Chrome(options=options)

    try:
        driver.get(url)

        # Wait up to 10 seconds for the announcement list to appear
        WebDriverWait(driver, 10).until(
            EC.presence_of_all_elements_located((By.CSS_SELECTOR, "ul.news-list li"))
        )

        html = driver.page_source
        soup = BeautifulSoup(html, "html.parser")

        filings = []
        announcements = soup.select("ul.news-list li")

        for ann in announcements[:10]:
            title = ann.get_text(strip=True)
            link_tag = ann.find("a")
            link = "https://www.sebi.gov.in" + link_tag["href"] if link_tag else "No link"
            filings.append({"title": title, "link": link})

        return filings

    finally:
        driver.quit()


def get_page():
    url = "https://www.sebi.gov.in/sebiweb/home/HomeAction.do?doListing=yes&sid=3"
    
    resp = requests.get(url)
    resp.raise_for_status()
    
    soup = BeautifulSoup(resp.text, "html.parser")
    filings = []
    
    table = soup.find("table", {"id": "sample_1"})
    if table:
        for row in table.find("tbody").find_all("tr"):
            cols = row.find_all("td")
            if len(cols) >= 2:
                date = cols[0].get_text(strip=True)
                link_tag = cols[1].find("a")
                if link_tag:
                    company = link_tag.get_text(strip=True)
                    link = link_tag["href"]
                    filings.append({
                        "company": company,
                        "link": link,
                        "date": date
                    })
    return filings


def main() -> None:
    # get_page()
    from pprint import pprint
    pprint(get_page())


if __name__ == "__main__":
    main()