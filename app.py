import streamlit as st
from summarizer import extract_text_from_pdf, summarize_text
from quiz_generator import generate_quiz
from streamlit_lottie import st_lottie
import requests

# -------- Animation loader --------

def load_lottie(url):
    r = requests.get(url)
    if r.status_code != 200:
        return None
    return r.json()

# Load animation
lottie_study = load_lottie("https://assets9.lottiefiles.com/packages/lf20_tno6cg2w.json")

# -------- Page Layout --------

st.set_page_config(page_title="EduPilot AI", page_icon="📚")

st.title("EduPilot AI")
st.subheader("Your AI Study Assistant for Every Course")

# Show animation
st_lottie(lottie_study, height=300)

st.write("Upload your study notes and let AI summarize them.")

uploaded_file = st.file_uploader("Upload a PDF file", type="pdf")

# -------- Processing --------

if uploaded_file is not None:

    text = extract_text_from_pdf(uploaded_file)

    with st.spinner("AI is reading your notes..."):

        summary = summarize_text(text)

    st.success("Summary Ready!")

    st.subheader("Summary")
    st.write(summary)

    st.subheader("Quiz Questions")

    quiz = generate_quiz(text)

    for q in quiz:
        st.write("•", q)