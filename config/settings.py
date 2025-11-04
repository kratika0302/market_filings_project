# config/settings.py
import os
from dotenv import load_dotenv
import google.generativeai as genai

# Load env file
load_dotenv()

# API Key
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Configure Gemini once globally
if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)

# Example watchlist
WATCHLIST = ["BARCLAYS BANK PLC","BANK OF NOVA SCOTIA","JPMorgan Chase Financial Co. LLC","BANK OF MONTREAL /CAN/","Morgan Stanley Bank of America Merrill Lynch Trust"]