
import os
from pypdf import PdfReader
from docx import Document

folder_path = 'C:/Users/prath/Desktop/AI-ENGINEER/miniProject/resumes'


def load_resume(file_path):

    if file_path.lower().endswith('.pdf'):

        reader = PdfReader(file_path)
        text = ''

        for page in reader.pages:
            text += (page.extract_text() or '') + '\n'

        print("TEXT EXTRACTED FROM PDF")
        return text

    elif file_path.lower().endswith('.docx'):

        reader = Document(file_path)
        text = ''

        for paragraph in reader.paragraphs:
            text += paragraph.text + '\n'

        print("TEXT EXTRACTED FROM DOCX")
        return text

    return None


def get_all_resumes():

    resumes = []

    for file_name in os.listdir(folder_path):

        file_path = os.path.join(folder_path, file_name)

        if file_name.lower().endswith(('.pdf', '.docx')):

            try:
                resume_text = load_resume(file_path)

                if resume_text and resume_text.strip():
                    resumes.append(resume_text)

            except Exception as e:
                print(f"Error reading {file_name}: {e}")

    return resumes
