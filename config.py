import google.generativeai as genai
import os

genai.configure(api_key = os.getenv("GCP_API_KEY"))

model = genai.GenerativeModel("models/gemini-2.5-flash")
