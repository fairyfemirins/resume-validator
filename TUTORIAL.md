# Resume Validator: Reproducible Tutorial

This tutorial guides you through setting up and running **Resume Validator** locally.

## Prerequisites
- Linux environment (tested on Ubuntu 22.04).
- Python 3.10+.
- `pip` and `virtualenv`.

## Step 1: Clone the Repository
```bash
 git clone https://github.com/fairyfemirins/resume-validator.git
 cd resume-validator
```

## Step 2: Set Up a Virtual Environment
```bash
 python3 -m venv venv
 source venv/bin/activate
```

## Step 3: Install Dependencies
```bash
 pip install -r requirements.txt
```

**Note:** If `requirements.txt` is missing, create it with:
```bash
 pip freeze > requirements.txt
```

## Step 4: Run the Flask Server
```bash
 python app.py
```

The server will start at `http://localhost:5006`.

## Step 5: Test the App
1. Open `http://localhost:5006` in your browser.
2. **Post a Job:** Click "Post a Job" and fill in the job details.
3. **Upload a Resume:** Click "Upload Resume" on a job posting and upload a PDF/DOCX file.
4. **View Feedback:** See the match score and suggestions for improvement.

## Step 6: Test with `curl` (Optional)
- To test the `/job/<id>` endpoint directly, use:
  ```bash
  curl -X POST -F "file=@test_resume.pdf" http://localhost:5006/job/1
  ```

## Troubleshooting
### 1. **Port 5006 in Use**
   - **Solution:** Kill the conflicting process:
     ```bash
     pkill -f "python app.py"
     ```
   - **Alternative:** Change the port in `app.py`:
     ```python
     if __name__ == '__main__':
         app.run(host='0.0.0.0', port=5007, debug=True)
     ```

### 2. **Resume Parsing Errors**
   - **Solution:** Ensure the resume is a valid PDF/DOCX file.
   - **Fallback:** Use a simple text-based resume for testing.

### 3. **Frontend Not Loading**
   - **Solution:** Clear your browser cache or try a different browser.

## License
MIT