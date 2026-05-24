import os
from PyPDF2 import PdfReader
import pandas as pd

def save_uploaded_file(uploaded_file, folder="uploads"):
    file_path = os.path.join(folder, uploaded_file.name)
    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())
    return file_path

def extract_text_from_pdf(file_path):
    reader = PdfReader(file_path)
    text = ""
    for page in reader.pages:
        text += page.extract_text() + "\n"
    return text

def parse_lab_csv(file_path):
    return pd.read_csv(file_path)