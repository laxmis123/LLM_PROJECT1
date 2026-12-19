import streamlit as st
from groq import Groq
st.set_page_config(page_title= "myapp_llm" , layout = "centered")
st.title("AI Interview Assistant")
st.caption("Launched by Laxmi K S")
st.caption("Practice interviews with AI-generated question and answers for interviews")
role = st.selectbox("Job role" , ["Python Developer", "ML Developer", "Data Analyst", "Software Engineer", "DevOps Engineer", "Network Engineer"])
difficulty = st.selectbox("Difficulty",["Beginner", "Intermediate", "Advance"])
mymodel = st.selectbox("Model",["qwen/qwen3.8-27b", "openai/gpt-oss-20b", "openai/gpt-oss-120b"])
key = st.secrets['GROQ_API_KEY']
prompt = "Give 5 Frequently asked Interview Questions with Answers for the job role" + role + " with " + difficulty + "difficulty level"
client = Groq(api_key = key)
if st.button("Generate"):
  response = client.chat.completions.create(
                          model = mymodel,
                          messages = [
                            {
                              "role" : "system",
                              "content" : "You are an expert and experienced Technical Interviewer"
                            },
                            {
                              "role" : "user",
                              "content" : prompt
                            } ],
    temperature = 0.3
  )
  st.write(response.choices[0].message.content)
