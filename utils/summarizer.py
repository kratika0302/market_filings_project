# # utils/summarizer.py
# import google.generativeai as genai

# def summarize_filing(filing):
#     """Summarize filing using Gemini"""
#     prompt = f"Summarize this SEC filing in one sentence:\n\n{filing['title']}\nLink: {filing['link']}"
#     model = genai.GenerativeModel("gemini-1.5-flash-latest")
#     response = model.generate_content(prompt)
#     return response.text.strip()

# utils/summarizer.py
import google.generativeai as genai
import os

# ✅ 1. Configure API key once (required for authentication)
genai.configure(api_key=os.environ.get("GOOGLE_API_KEY"))

# ✅ 2. Initialize model once at the top (don’t recreate it on every call)
model = genai.GenerativeModel("models/gemini-2.5-flash")

def summarize_filing(filing):
    """Summarize filing using Gemini"""
    prompt = f"Summarize this SEC filing in one sentence:\n\n{filing.get('title', 'No title')}\nLink: {filing.get('link', 'No link')}"
    
    try:
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        print(f"[⚠️ Gemini summarization failed] {e}")
        # Fallback: return title if summary fails
        return filing.get("title", "Summary unavailable")


