from PyPDF2 import PdfReader
from docx import Document

def extract_text_from_pdf(file_path):
    reader = PdfReader(file_path)
    text = ""
    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + "\n"
    return text

def extract_text_from_docx(file_path):
    doc = Document(file_path)
    text = ""
    for para in doc.paragraphs:
        text += para.text + "\n"
    return text

import openai
import os
from dotenv import load_dotenv
load_dotenv()
from openai import OpenAI

from openai import OpenAI

client = OpenAI()  # uses OPENAI_API_KEY from env

def summarize_text(text):
    response = client.chat.completions.create(
        model="gpt-4o-mini",  # safer + cheaper
        messages=[
            {"role": "system", "content": "You are a helpful assistant that summarizes resumes."},
            {"role": "user", "content": f"Summarize this resume in a concise, readable format:\n\n{text}"}
        ]
    )

    return response.choices[0].message.content

import streamlit as st

st.title("Resume Summarizer Chatbot")

resume_file = st.file_uploader("Upload your resume (PDF or DOCX)", type=["pdf", "docx"])

if resume_file:
    # Save the uploaded file temporarily
    with open(resume_file.name, "wb") as f:
        f.write(resume_file.getbuffer())
    
    # Extract text
    if resume_file.type == "application/pdf":
        text = extract_text_from_pdf(resume_file.name)
    else:
        text = extract_text_from_docx(resume_file.name)
    
    st.text_area("Resume Content", text, height=300)
    
    if st.button("Summarize Resume"):
        with st.spinner("Summarizing..."):
            summary = summarize_text(text)
        st.subheader("Summary")
        st.write(summary)