import streamlit as st
import groq as Groq
st.set_page_config(page_title= "myapp_llm" , layout = "centered")
st.title("AI Interview Assistant")
st.caption("Launched by Laxmi K S")
st.caption("Practice interviews with AI-generated question and answers for interviews")
role = st.selectbox("Job role" , ["Python Developer", "ML Developer", "Data Analyst", "Software Engineer", "DevOps Engineer", "Network Engineer"])
role = st.selectbox("Difficulty",["Beginner", "Intermediate", "Advance"])
