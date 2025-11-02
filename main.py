# main.py

from pipelines.us_pipeline import run_us_pipeline
from services.india_service import get_page
import json

def main():
    print("🔎 Market Filings Checker")
    print("=========================")
    print("1. US Market (SEC)")
    print("2. Indian Market (MCA / SEBI)")
    print("=========================")

    choice = input("Enter your choice (1 or 2): ").strip()

    if choice == "1":
        print("\nFetching US Market Filings...\n")
        run_us_pipeline()
    elif choice == "2":
        print("\nFetching Indian Market Filings...\n")
        print(json.dumps(get_page(), indent=2))  
    else:
        print("\n❌ Invalid choice. Please select 1 or 2.")

if __name__ == "__main__":
    main()
