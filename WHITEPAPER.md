# AI-Powered Resume Validator: Design and Rationale

## 1. Introduction
Job fraud is a growing problem, with studies estimating that **up to 40% of resumes contain false information**. Companies lack tools to efficiently verify applicant credentials, leading to costly hiring mistakes. This project aims to solve this problem with an **AI-powered resume validator**.

---

## 2. Design Decisions

### 2.1 Technology Stack
- **Backend:** Flask (Python) for simplicity and rapid development.
- **Frontend:** Bootstrap (HTML/CSS/JavaScript) for responsive design.
- **AI:** spaCy (NLP), PyPDF2 (document extraction), scikit-learn (trust score model).

**Rationale:**
- Flask is lightweight and easy to extend.
- Bootstrap ensures a mobile-friendly UI with minimal effort.
- AI tools provide scalable document validation.

### 2.2 Core Features
1. **Job Listings:** Companies can post job openings.
2. **Document Upload:** Applicants upload resumes and supporting documents.
3. **AI Validation:** Check for fake degrees, verify work experience, and match skills to job requirements.
4. **Trust Score:** Generate a score based on document authenticity and relevance.

**Rationale:**
- Focus on **core functionality** first (MVP).
- Extensibility for future features (e.g., user accounts, automated interviews).

### 2.3 Challenges
- **Document Validation:** AI must handle diverse document formats (PDF, DOCX, images).
- **Data Privacy:** Secure storage of sensitive applicant documents.
- **Scalability:** Handle large volumes of job listings and applications.

---

## 3. Future Work
- **User Accounts:** Companies and applicants can create profiles.
- **Automated Interviews:** AI-powered video interviews.
- **Skill Assessments:** Online tests for applicants.
- **Analytics:** Insights for companies (e.g., average trust score per job).

---

## 4. Conclusion
This project demonstrates how **AI-powered document validation** can address gaps in the hiring process. By focusing on **simplicity, scalability, and extensibility**, it provides a foundation for future enhancements.

## License
MIT