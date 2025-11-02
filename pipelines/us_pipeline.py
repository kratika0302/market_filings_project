# pipelines/us_pipeline.py
from config.settings import WATCHLIST
from services.sec_service import fetch_recent_sec_filings
from utils.summarizer import summarize_filing
from utils.notifier import send_alert

def run_us_pipeline():
    filings = fetch_recent_sec_filings()
    if not filings:
        print("⚠️ No recent SEC filings found.")
        return

    print(f"🔍 Found {len(filings)} filings in feed")
    for f in filings:
        print("RAW Filing:", f["title"])

    for filing in filings:
        for company in WATCHLIST:
            if company.lower() in filing["title"].lower():
                summary = summarize_filing(filing)
                send_alert(company, filing, summary)
