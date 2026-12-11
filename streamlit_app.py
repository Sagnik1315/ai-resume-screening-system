
import os
import json
import tempfile
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv

# ==========================================
# 1. APPLICATION CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AI Resume Screening System",
    page_icon="📄",
    layout="wide"
)

load_dotenv()

# Load API key from Streamlit Cloud secrets if available
try:
    if not os.getenv("GROQ_API_KEY"):
        os.environ["GROQ_API_KEY"] = st.secrets["GROQ_API_KEY"]
except Exception:
    pass


# Import existing project modules
from utils.resume_reader import extract_resume_text
from services.jd_extractor import extract_job_requirements
from services.resume_extractor import extract_resume_data
from services.resume_matcher import (
    evaluate_candidate,
    calculate_overall_score
)


# ==========================================
# 2. APPLICATION HEADER
# ==========================================

st.title("📄 AI-Powered Resume Screening System")

st.write(
    "Analyze candidate resumes against job descriptions "
    "using AI-powered extraction and requirement matching."
)

st.divider()


# ==========================================
# 3. RESUME UPLOAD
# ==========================================

st.subheader("1. Upload Candidate Resume")

resume_file = st.file_uploader(
    "Choose a resume",
    type=["pdf", "docx"],
    help="Upload a PDF or DOCX resume."
)


# ==========================================
# 4. JOB DESCRIPTION INPUT
# ==========================================

st.subheader("2. Enter Job Description")

jd_text = st.text_area(
    "Paste the HR job description below",
    height=250,
    placeholder="Enter the complete job description here..."
)


# ==========================================
# 5. SCREENING SETTINGS
# ==========================================

st.subheader("3. Screening Settings")

selection_threshold = st.slider(
    "Selection threshold (%)",
    min_value=0,
    max_value=100,
    value=60
)


# ==========================================
# 6. SCREEN CANDIDATE
# ==========================================

if st.button("🚀 Screen Candidate", type="primary"):

    if resume_file is None:
        st.error("Please upload a candidate resume.")

    elif not jd_text.strip():
        st.error("Please enter a job description.")

    elif not os.getenv("GROQ_API_KEY"):
        st.error("Groq API key is missing. Configure GROQ_API_KEY.")

    else:

        temp_path = None

        try:

            with st.spinner("Processing candidate resume..."):

                # Save uploaded resume temporarily
                file_extension = Path(resume_file.name).suffix.lower()

                with tempfile.NamedTemporaryFile(
                    delete=False,
                    suffix=file_extension
                ) as temp_file:

                    temp_file.write(resume_file.getvalue())
                    temp_path = temp_file.name

                # Extract resume text
                resume_text = extract_resume_text(temp_path)

                if not resume_text.strip():
                    raise ValueError(
                        "No readable text found in the resume."
                    )

                # Extract HR requirements
                job_requirements = extract_job_requirements(jd_text)

                # Extract candidate information
                resume_data = extract_resume_data(resume_text)

                # Evaluate candidate
                evaluation = evaluate_candidate(
                    job_requirements,
                    resume_data
                )

                # Calculate match score
                score_result = calculate_overall_score(
                    evaluation,
                    job_requirements
                )

                match_percentage = score_result[
                    "final_match_percentage"
                ]

                candidate_name = (
                    resume_data.candidate_name
                    or "Unknown Candidate"
                )

                # Selection decision
                if match_percentage >= selection_threshold:
                    selection_status = "SELECTED"
                else:
                    selection_status = "NOT SELECTED"

            # ==========================================
            # 7. DISPLAY RESULTS
            # ==========================================

            st.success("Resume screening completed successfully!")

            st.divider()

            st.header("📊 Final Screening Report")

            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric(
                    "Candidate",
                    candidate_name
                )

            with col2:
                st.metric(
                    "Match Percentage",
                    f"{match_percentage}%"
                )

            with col3:
                st.metric(
                    "Selection Threshold",
                    f"{selection_threshold}%"
                )

            st.subheader("Final Decision")

            if selection_status == "SELECTED":
                st.success("✅ SELECTED")
            else:
                st.warning("❌ NOT SELECTED")

            st.divider()

            # Category scores
            st.subheader("Category Scores")

            for category, score in score_result[
                "category_scores"
            ].items():

                category_name = category.replace(
                    "_", " "
                ).title()

                if score is None:
                    st.write(f"**{category_name}:** Not applicable")
                else:
                    st.write(f"**{category_name}:** {score} points")

            st.progress(match_percentage / 100)

            # Matched and missing requirements
            st.divider()

            st.subheader("Requirement Evaluation")

            for category, result in evaluation.items():

                with st.expander(
                    category.replace("_", " ").title()
                ):

                    if "matched" in result:

                        st.write("✅ Matched")
                        st.write(
                            result["matched"] or "None"
                        )

                        st.write("❌ Missing")
                        st.write(
                            result["missing"] or "None"
                        )

                        if result.get("evidence"):
                            st.write("Evidence")
                            st.json(result["evidence"])

                    elif "status" in result:

                        st.write(
                            "Experience Status:",
                            result["status"]
                        )

                        st.write(
                            "Required Years:",
                            result["required"]
                        )

                        st.write(
                            "Candidate Years:",
                            result["candidate"]
                        )

            # Download screening report
            report = {
                "candidate_name": candidate_name,
                "job_title": job_requirements.job_title,
                "match_percentage": match_percentage,
                "selection_threshold": selection_threshold,
                "selection_status": selection_status,
                "category_scores": score_result[
                    "category_scores"
                ],
                "evaluation": evaluation
            }

            st.divider()

            st.download_button(
                label="📥 Download Screening Report",
                data=json.dumps(report, indent=4),
                file_name="screening_report.json",
                mime="application/json"
            )

        except Exception as error:

            st.error(
                "An error occurred during screening:"
            )

            st.exception(error)

        finally:

            # Delete temporary resume file
            if temp_path and os.path.exists(temp_path):
                os.remove(temp_path)


# ==========================================
# 8. FOOTER
# ==========================================

st.divider()

st.caption(
    "AI Resume Screening System | "
    "Developed using Python, Groq LLM and Streamlit"
)
