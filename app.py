from dotenv import load_dotenv

load_dotenv()

import streamlit as st
import os
import google.generativeai as genai

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

##function to load gemini pro model and get response
model=genai.GenerativeModel("gemini-2.5-pro")
def get_gemini_response(prompt):
    response = model.generate_content(prompt)
    return response.text


# initialize streamlit app

st.set_page_config(page_title="Gemini Pro Chatbot", page_icon=":robot_face:")
st.title("Gemini Pro Chatbot")
input = st.text_input("You: ", placeholder="Ask me anything!")
submit = st.button("send")

# when submit is clicked

if submit:
    response=get_gemini_response(input)
    st.subheader("The Response is")
    st.write(response)
