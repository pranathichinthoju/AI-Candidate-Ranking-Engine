import os
from docx import Document

path = r"C:\Users\prana\OneDrive\Desktop\AI-Candidate-Ranking-Engine\data\job_description.docx"

print("Exists:", os.path.exists(path))

doc = Document(path)

print("Opened Successfully!")
print("Paragraphs:", len(doc.paragraphs))