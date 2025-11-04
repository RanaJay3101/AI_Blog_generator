import google.generativeai as genai
from apikey import google_gemini_api_key

genai.configure(
    api_key=google_gemini_api_key
)


