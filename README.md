# AI-Powered Resume Screening and Job Requirement Matching System

An AI-powered resume screening application built with **Python, Groq LLM, and Pydantic** that analyzes candidate resumes, extracts job requirements, and evaluates how well a candidate matches a job description.

The system automates the initial resume screening process by extracting structured information from resumes and comparing it against HR-defined requirements.

## 🚀 Project Overview

Recruiters often receive a large number of resumes for a single job opening. Manually reviewing every resume can be time-consuming.

This project aims to simplify the initial screening process using Large Language Models (LLMs).

The application:
- Extracts text from PDF and DOCX resumes.
- Uses Groq LLM to extract structured candidate information.
- Reads job descriptions and identifies HR requirements.
- Validates extracted information using Pydantic models.
- Compares candidate skills, education, experience, and certifications with job requirements.
- Calculates an overall resume match percentage.
- Generates a screening report with a selection decision.

## ✨ Features

- **Resume Extraction:** Supports PDF and DOCX resume formats.
- **AI-Based Information Extraction:** Uses Groq LLM to convert unstructured resume content into structured JSON.
- **Job Requirement Extraction:** Identifies required skills, preferred skills, education, experience, certifications, and responsibilities from job descriptions.
- **Data Validation:** Uses Pydantic to validate extracted resume and job requirement data.
- **Skill Matching:** Compares required skills against candidate skills and project experience.
- **Education Matching:** Evaluates candidate qualifications against job requirements.
- **Experience Evaluation:** Checks whether the candidate meets the minimum experience requirement.
- **Certification Matching:** Compares required certifications with candidate certifications.
- **Weighted Scoring:** Calculates a match percentage based on applicable screening categories.
- **Automated Screening Decision:** Displays SELECTED or NOT SELECTED based on a configurable score threshold.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Groq API | AI-powered information extraction |
| LLM (`openai/gpt-oss-120b`) | Resume and job description processing |
| Pydantic | Data validation and structured models |
| PyMuPDF | PDF text extraction |
| python-docx | DOCX text extraction |
| Tkinter | Resume file selection dialog |
| JSON | Structured data representation |
| uv | Python project and dependency management |
| Regular Expressions | Text and skill normalization |

## 📂 Project Structure

```text
ai-resume-screening-system/
│
├── input/
│   └── JobDescription.txt
│
├── model/
│   ├── job_model.py
│   └── resume_model.py
│
├── services/
│   ├── jd_extractor.py
│   ├── resume_extractor.py
│   └── resume_matcher.py
│
├── utils/
│   ├── jd_reader.py
│   └── resume_reader.py
│
├── reports/
│
├── .env
├── .gitignore
├── main.py
├── pyproject.toml
└── README.md
```

### Folder Description

- `input/` – Contains the job description provided by HR.
- `model/` – Contains Pydantic models for resume and job requirement validation.
- `services/` – Contains AI extraction, candidate evaluation, and matching logic.
- `utils/` – Contains utility functions for reading resumes and job descriptions.
- `reports/` – Reserved for screening reports.
- `main.py` – Entry point of the application.

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Sagnik1315/ai-resume-screening-system.git
```

### 2. Navigate to the Project Directory

```bash
cd ai-resume-screening-system
```

### 3. Install Dependencies

This project uses `uv` for dependency management.

Install uv if it is not already installed:

```bash
pip install uv
```

Install the project dependencies:

```bash
uv sync
```

### 4. Configure Environment Variables

Create a `.env` file in the project root directory.

Add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Get your API key from [Groq Console](https://console.groq.com/).

**Important:** Never upload your `.env` file or expose your API key publicly.

### 5. Add a Job Description

Place the HR job description inside:

```text
input/JobDescription.txt
```

The application reads this file during execution.

## ▶️ How to Run

Run the application from the project directory:

```bash
uv run main.py
```

### Application Workflow

1. Launch the application.
2. Select a candidate's PDF or DOCX resume.
3. Extract resume text.
4. Read the HR job description.
5. Use Groq LLM to extract job requirements.
6. Use Groq LLM to extract candidate information.
7. Validate both structured outputs using Pydantic.
8. Evaluate the candidate against the job requirements.
9. Calculate the overall match percentage.
10. Display the final screening report and selection status.

## 📊 Resume Matching and Scoring

The application uses a weighted scoring system to evaluate candidates.

| Screening Category | Weight |
|---|---:|
| Required Skills | 60% |
| Preferred Skills | 10% |
| Education | 20% |
| Experience | 5% |
| Certifications | 5% |
| **Total** | **100%** |

### Scoring Method

Each applicable category receives a score based on the percentage of matched requirements.

The final score is calculated using:

```text
Final Match Percentage =
(Total Weighted Score / Applicable Weight) × 100
```

Categories that are not applicable, such as certifications when none are required, are excluded from the calculation.

Project experience is considered evidence when matching required skills and is not scored a second time.

### Selection Decision

The current application uses a configurable selection threshold of **60%**.

- Match percentage ≥ 60% → SELECTED
- Match percentage < 60% → NOT SELECTED

The threshold is a configurable screening rule, not an actual hiring decision.

## 🔮 Future Improvements

- [ ] Support screening multiple resumes in a single run.
- [ ] Build a web-based user interface.
- [ ] Generate downloadable PDF screening reports.
- [ ] Add candidate ranking and comparison.
- [ ] Improve semantic skill matching.
- [ ] Add detailed explanations for matched and missing requirements.
- [ ] Store screening results in a database.
- [ ] Allow HR to enter job requirements through an interactive form.

## ⚠️ Disclaimer

This project is developed for educational and demonstration purposes.

The generated match percentage and selection status are automated screening estimates. They should not be treated as definitive hiring decisions. Human review is necessary before making recruitment decisions.

## 👨‍💻 Author

**Sagnik Banerjee**

B.Tech – Electronics & Communication Engineering

- GitHub: [Sagnik1315](https://github.com/Sagnik1315)

---

⭐ If you find this project interesting, consider giving the repository a star!
