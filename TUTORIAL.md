# AI-Powered Resume Validator: Reproducible Tutorial

## 1. Prerequisites
- Python 3.8+
- Git

---

## 2. Setup
```bash
# Clone the repository
git clone https://github.com/fairyfemirins/resume-validator.git
cd resume-validator

# Set up a virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

---

## 3. Run the Application
```bash
# Start the Flask development server
python3 app.py
```

Open your browser and navigate to:
```
http://127.0.0.1:5000
```

---

## 4. Test the Features

### 4.1 Post a Job
1. Click "Post a Job" on the homepage.
2. Fill in the job title, description, and requirements.
3. Click "Post Job".

Expected output:
- A success message: "Job posted successfully!"

### 4.2 Apply for a Job
1. Click "Apply Now" on the homepage.
2. Upload a resume (PDF/DOCX) and supporting documents (PDF/JPG/PNG).
3. Click "Submit Application".

Expected output:
- A success message: "Application submitted successfully!"
- Files saved in the `uploads/` directory.

---

## 5. Extend the Application
- **Add AI Validation:** Use spaCy and PyPDF2 to parse and validate documents.
- **Add User Accounts:** Use SQLite or Firebase for user profiles.
- **Deploy:** Host on Render, Vercel, or AWS.

---

## 6. License
MIT