import os
import sys
from flask import Flask, render_template, request

# Fix import path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# Import your processing function
from utils.process import process_resumes

# Initialize app
app = Flask(__name__)

# Fix uploads folder
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Fix NLTK (important for deploy)
import nltk
nltk.download('punkt')

# Home route
@app.route('/')
def home():
    return render_template('index.html')

# Match route
@app.route('/match', methods=['POST'])
def match():
    try:
        resume_file = request.files['resume']
        job_description = request.form['job_description']

        # Save uploaded file
        file_path = os.path.join(UPLOAD_FOLDER, resume_file.filename)
        resume_file.save(file_path)

        # Process resume
        result = process_resumes(file_path, job_description)

        return result

    except Exception as e:
        return f"Error: {str(e)}"

# Run locally
if __name__ == '__main__':
    app.run(debug=True)