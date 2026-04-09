import streamlit as st
from utils import extract_text, match_score

st.title("AI Resume Analyzer")

uploaded_file = st.file_uploader("Upload Resume", type=["pdf"])
job_desc = st.text_area("Paste Job Description")

if uploaded_file and job_desc:
    resume_text = extract_text(uploaded_file)
    score = match_score(resume_text, job_desc)

    st.write(f"Match Score: {score}%")
    
#streamlit run app.py