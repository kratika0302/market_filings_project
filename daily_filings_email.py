import os
import json
import html
import datetime
from dotenv import load_dotenv

from services.india_service import get_page
from pipelines.us_pipeline import run_us_pipeline
from email_service.sender import send_email
from config.settings import WATCHLIST

# Load environment variables
load_dotenv()

EMAIL_TO = os.getenv("TEST_EMAIL_TO")


def fetch_watchlist_filings():
    """Fetch filings from both India and US and filter by watchlist."""
    print(" Fetching filings for watchlist...")

    india_data = get_page() or []
    us_data = run_us_pipeline() or []
    combined_data = india_data + us_data

    filtered = []
    for company in WATCHLIST:
        company_clean = company.lower().replace(" llc", "").replace("/can/", "").strip()
        for filing in combined_data:
            text = json.dumps(filing).lower()
            # Relaxed fuzzy matching
            if any(part in text for part in company_clean.split()):
                filtered.append(filing)
                break  # prevent duplicates

    print(f" Found {len(filtered)} filings matching watchlist.")
    return filtered


def generate_email_html(filings):
    """Generate HTML email body with alert and summary sections."""
    if not filings:
        return f"""
        <html><body>
        <h2>Watchlist Filings Update — {datetime.date.today()}</h2>
        <p>No new filings found for your watchlist today.</p>
        </body></html>
        """

    alerts_html = ""
    rows = ""
    alert_count = 0

    for f in filings:
        company = html.escape(f.get("company", "N/A"))
        title = html.escape(f.get("title", "N/A"))
        date = f.get("date", "N/A")
        source = f.get("source", "Unknown")
        link = f.get("link") or f.get("url") or ""
        summary = html.escape(f.get("summary", "").strip())

        # Filing alert section (only if summary is meaningful)
        if summary:
            alert_count += 1
            alerts_html += f"""
            <div style="margin-bottom:15px;padding:10px;border:1px solid #ccc;border-radius:10px;">
                <h3> Filing Alert!</h3>
                <p><strong>Company:</strong> {company}</p>
                <p><strong>Title:</strong> {title}</p>
                {'<p><strong>Link:</strong> <a href="' + link + '">View Filing</a></p>' if link else ''}
                <p><strong>Summary:</strong> {summary}</p>
            </div>
            """

        # Always include filing in summary table
        rows += f"<tr><td>{company}</td><td>{title}</td><td>{date}</td><td>{source}</td></tr>"

    if not alerts_html:
        alerts_html = "<p>No highlighted filings today (no summaries available).</p>"

    html_body = f"""
    <html>
    <body>
        <h2> Watchlist Filings Update — {datetime.date.today()}</h2>
        {alerts_html}
        <h3> Summary Table</h3>
        <table border="1" cellspacing="0" cellpadding="6">
            <tr><th>Company</th><th>Title</th><th>Date</th><th>Source</th></tr>
            {rows}
        </table>
        <br/>
        <p>— Market Filings Watcher</p>
    </body>
    </html>
    """
    return html_body


def main():
    if not EMAIL_TO:
        print(" ERROR: TEST_EMAIL_TO not set in environment variables.")
        return

    filings = fetch_watchlist_filings()
    html_content = generate_email_html(filings)
    subject = f"Watchlist Filings Update — {datetime.date.today()}"
    body = "Here are the latest filings for your watchlist companies."

    try:
        send_email(
            to=EMAIL_TO,
            subject=subject,
            body=body,
            html=html_content,
        )
        print(f" Email sent successfully to {EMAIL_TO}.")
    except Exception as e:
        print(f" Email sending failed: {e}")


if __name__ == "__main__":
    main()



