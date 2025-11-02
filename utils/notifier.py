def send_alert(company, filing, summary):
    """Send filing alert (console version)"""
    print("\n📢 Filing Alert!")
    print(f"Company: {company}")
    print(f"Title: {filing['title']}")
    print(f"Link: {filing['link']}")
    print(f"Summary: {summary}")
