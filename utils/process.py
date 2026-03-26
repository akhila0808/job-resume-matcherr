import pdfplumber
import docx
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def extract_text_from_pdf(file_path):
    text = ""
    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            text += page.extract_text() or ""
    return text

def extract_text_from_docx(file_path):
    doc = docx.Document(file_path)
    return "\n".join([para.text for para in doc.paragraphs])

def extract_text(file_path):
    if file_path.endswith(".pdf"):
        return extract_text_from_pdf(file_path)
    elif file_path.endswith(".docx"):
        return extract_text_from_docx(file_path)
    else:
        return ""

def process_resumes(file_path, job_description):
    resume_text = extract_text(file_path)

    if not resume_text:
        return "Error: Unable to read file"

    # Vectorize text
    text = [resume_text, job_description]
    cv = CountVectorizer()
    matrix = cv.fit_transform(text)

    # Cosine similarity
    similarity = cosine_similarity(matrix)[0][1]
    score = round(similarity * 100, 2)

    return f"Match Score: {score}%"