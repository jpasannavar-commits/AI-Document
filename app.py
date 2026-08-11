import streamlit as st

import os
from dotenv import load_dotenv
import google.generativeai as genai
load_dotenv()
api_key=os.getenv("GOOGLE_API_KEY")
genai.configure(api_key=api_key)
#load model
model=genai.GenerativeModel("gemini-3.5-flash")

st.title("Ai Document Assistant")

question=st.text_input("ask anything")

if st.button("Generate"):
    if question:
        response=model.generate_content(question)
        st.write(response.text)