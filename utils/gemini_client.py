# import os
# import google.generativeai as genai
# from dotenv import load_dotenv

# load_dotenv()

# genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# def gemini_generate(prompt, model=None):
#     """Generate response using Gemini model."""
#     model = model or os.getenv("GEMINI_MODEL", "gemini-1.5-flash")
#     response = genai.GenerativeModel(model).generate_content(prompt)
#     return response.text


import google.generativeai as genai
import time
from dotenv import load_dotenv
import os

load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

def gemini_generate(prompt, model="gemini-2.0-flash", retries=3):
    """Generate text with Gemini model and retry if quota is hit."""
    for attempt in range(retries):
        try:
            response = genai.GenerativeModel(model).generate_content(prompt)
            return response.text
        except Exception as e:
            if "429" in str(e) or "ResourceExhausted" in str(e):
                wait_time = (2 ** attempt) * 2
                print(f"⚠️ Rate limit hit. Retrying in {wait_time}s...")
                time.sleep(wait_time)
            else:
                raise e
    return "⚠️ Gemini API temporarily unavailable. Please try again later."
