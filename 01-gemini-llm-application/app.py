from dotenv import load_dotenv
load_dotenv()  #loading all environment variables

import streamlit as st
import os
import google.generativeai as genai

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

#function to load Gemini Pro model and get responses
model=genai.GenerativeModel("gemini-3.5-flash-lite")
def get_gemini_respone(question):
    response=model.generate_content(question)
    return response.text

st.set_page_config(page_title="Q&A Demo")

st.header("Gemini LLM Application")

input=st.text_input("Input: ",key="input")
submit=st.button("Ask a question")

#When submit is clicked

if submit:
    response=get_gemini_respone(input)
    st.subheader("The response is")
    st.write(response)
     