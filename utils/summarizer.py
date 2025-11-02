# utils/summarizer.py
import google.generativeai as genai

def summarize_filing(filing):
    """Summarize filing using Gemini"""
    prompt = f"Summarize this SEC filing in one sentence:\n\n{filing['title']}\nLink: {filing['link']}"
    model = genai.GenerativeModel("gemini-pro")
    response = model.generate_content(prompt)
    return response.text.strip()
