import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

try:
    models=[m.name for m in genai.list_model() if 'generatecontent' in m.supported_methods]
    for m in models:
        print(m)
except Exception as e:
    print(f"Error list models: {e}")