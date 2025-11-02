from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

def run_india_pipeline():
    print("\nFetching all SEBI corporate filings using Selenium...\n")

    # Setup Chrome options
    options = webdriver.ChromeOptions()
    options.add_argument("--headless")  # run in background; comment out for debugging
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    # Start Chrome driver with version matching your Chrome (140.0.7339.186)
    # driver = webdriver.Chrome(
    #     service=Service(ChromeDriverManager(version="140.0.7339.186").install()),
    #     options=options
    # )
    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager(driver_version="140.0.7339.186").install()),
        options=options
    )


    try:
        # SEBI Company Announcements page
        url = "https://www.sebi.gov.in/sebiweb/home/HomeAction.do?doListing=yes&type=Company+Announcements"
        driver.get(url)

        # Wait for the table of filings to load
        wait = WebDriverWait(driver, 15)
        table = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "table.table")))

        # Get all table rows, skipping header
        rows = table.find_elements(By.TAG_NAME, "tr")[1:]
        filings = []

        for row in rows:
            cols = row.find_elements(By.TAG_NAME, "td")
            if len(cols) >= 3:
                company = cols[0].text.strip()
                date = cols[1].text.strip()
                link_tag = cols[2].find_elements(By.TAG_NAME, "a")
                link = link_tag[0].get_attribute("href") if link_tag else "No link available"
                filings.append({"company": company, "date": date, "link": link})

        if not filings:
            print("❌ No filings found")
        else:
            print("=== All SEBI Filings ===")
            for f in filings:
                print(f"{f['date']} | {f['company']} -> {f['link']}")
            print("=======================\n")

    except Exception as e:
        print(f"❌ Error fetching SEBI filings: {e}")
    finally:
        driver.quit()
