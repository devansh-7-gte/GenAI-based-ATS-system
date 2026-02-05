from dotenv import load_dotenv
import streamlit as st
import google.generativeai as genai
import pdf2image
from PIL import Image
import os
import io
import base64

load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

def generate_response(prompt, pdf_content, input_txt):
    model = genai.GenerativeModel("gemini-2.5-flash")
    response = model.generate_content([prompt, pdf_content[0], input_txt])
    return response.text

def input_pdf_setup(uploaded_file):
    if uploaded_file is not None:
        images = pdf2image.convert_from_bytes(uploaded_file.read())
        first_page = images[0]
        img_byte_arr = io.BytesIO()
        first_page.save(img_byte_arr, format="JPEG")
        img_byte_arr.getvalue()
        pdf_parts = [{
            "mime_type": "image/jpeg",
            "data": base64.b64encode(img_byte_arr.getvalue()).decode()
        }]
        return pdf_parts
    else:
        raise FileNotFoundError("Please upload a valid PDF file")

st.set_page_config(page_title="ATS Alignment Test", page_icon=":robot_face:", layout="wide")
st.title("ATS Alignment Test")

input_text = st.text_area("Enter the Job Description and Requirements")

uploaded_file = st.file_uploader("Upload Your Resume in PDF format", type=["pdf"])

if uploaded_file is not None:
    st.write(f"{uploaded_file} submitted successfully")

submit1 = st.button("Tell me about your resume")
submit2 = st.button("How can I improve")
submit3 = st.button("Keywords missing")
submit4 = st.button("Perform ATS Alignment Test")

input_prompt1 = """
You are an experienced Technical Human Resource Manager,your task is to review the provided resume against the job description. 
Please share your professional evaluation on whether the candidate's profile aligns with the role. 
Highlight the strengths and weaknesses of the applicant in relation to the specified job requirements.
"""

input_prompt3 = """
You are an skilled ATS (Applicant Tracking System) scanner with a deep understanding of data science and ATS functionality, 
your task is to evaluate the resume against the provided job description. give me the percentage of match if the resume matches
the job description. First the output should come as percentage and then keywords missing and last final thoughts.
"""

input_prompt4 = """
You are an skilled ATS (Applicant Tracking System) scanner with a deep understanding of data science and ATS functionality, 
your task is to evaluate the resume against the provided job description. give me the percentage of match if the resume matches
the job description. First the output should come as percentage and then keywords missing and last final thoughts.
"""

if submit1:
    if uploaded_file is not None:
        pdf_content = input_pdf_setup(uploaded_file)
        response = generate_response(input_prompt1, pdf_content, input_text)
        st.subheader("The Repsonse is")
        st.write(response)
    else:
        st.write("Please upload the resume")

elif submit3:
    if uploaded_file is not None:
        pdf_content = input_pdf_setup(uploaded_file)
        response = generate_response(input_prompt3, pdf_content, input_text)
        st.subheader("The Repsonse is")
        st.write(response)
    else:
        st.write("Please uplaod the resume")

elif submit4:
    if uploaded_file is not None:
        pdf_content = input_pdf_setup(uploaded_file)
        response = generate_response(input_prompt4, pdf_content, input_text)
        st.subheader("The Repsonse is")
        st.write(response)
    else:
        st.write("Please uplaod the resume")
