
# ==============================================
# AI-POWERED RESUME SCREENING SYSTEM
# Main Application
# ==============================================

import tkinter as tk
from tkinter import filedialog
from pathlib import Path
import json

# Import utility modules
from utils.resume_reader import extract_resume_text
from utils.jd_reader import read_job_description

# Import AI extraction services
from services.jd_extractor import extract_job_requirements
from services.resume_extractor import extract_resume_data

# Import matching and scoring services
from services.resume_matcher import (
    evaluate_candidate,
    calculate_overall_score
)


# ==============================================
# STEP 1: SELECT CANDIDATE RESUME
# ==============================================

root = tk.Tk()
root.withdraw()

resume_path = filedialog.askopenfilename(
    title="Select Candidate Resume",
    filetypes=[
        ("Resume Files", "*.pdf *.docx"),
        ("PDF Files", "*.pdf"),
        ("Word Files", "*.docx")
    ]
)

root.destroy()


# ==============================================
# STEP 2: START APPLICATION
# ==============================================

if not resume_path:

    print("\nNo resume selected! Application stopped.")

else:

    try:

        print("\n========================================")
        print("       AI RESUME SCREENING SYSTEM")
        print("========================================")


        # ==============================================
        # STEP 3: EXTRACT RESUME TEXT
        # ==============================================

        print("\n========== RESUME EXTRACTION ==========\n")

        resume_text = extract_resume_text(resume_path)

        print("Resume selected:", resume_path)
        print("\nResume text extracted successfully!")


        # ==============================================
        # STEP 4: READ HR JOB DESCRIPTION
        # ==============================================

        print("\n========== JOB DESCRIPTION ==========\n")

        project_path = Path(__file__).resolve().parent

        jd_path = project_path / "input" / "JobDescription.txt"

        jd_text = read_job_description(jd_path)

        print(jd_text)


        # ==============================================
        # STEP 5: EXTRACT HR REQUIREMENTS USING GROQ
        # ==============================================

        print("\n========== AI PROCESSING JOB DESCRIPTION ==========\n")

        job_requirements = extract_job_requirements(jd_text)

        print("HR requirements extracted and validated successfully!")

        print("\n========== STRUCTURED HR REQUIREMENTS ==========\n")

        print(job_requirements.model_dump_json(indent=4))


        # ==============================================
        # STEP 6: EXTRACT CANDIDATE DATA USING GROQ
        # ==============================================

        print("\n========== AI PROCESSING RESUME ==========\n")

        resume_data = extract_resume_data(resume_text)

        print("Candidate information extracted and validated successfully!")

        print("\n========== STRUCTURED RESUME DATA ==========\n")

        print(resume_data.model_dump_json(indent=4))


        # ==============================================
        # STEP 7: EVALUATE CANDIDATE
        # ==============================================

        print("\n========== CANDIDATE EVALUATION ==========\n")

        evaluation = evaluate_candidate(
            job_requirements,
            resume_data
        )

        print(json.dumps(evaluation, indent=4))


        # ==============================================
        # STEP 8: CALCULATE WEIGHTED MATCH SCORE
        # ==============================================

        print("\n========== CALCULATING MATCH SCORE ==========\n")

        score_result = calculate_overall_score(
            evaluation,
            job_requirements
        )


        
# ==============================================
# STEP 9: FINAL CANDIDATE SELECTION DECISION
# ==============================================

        print("\n========================================")
        print("          FINAL SCREENING REPORT")
        print("========================================")
        
        candidate_name = resume_data.candidate_name or "Unknown Candidate"
        
        match_percentage = score_result["final_match_percentage"]
        
        # Selection threshold
        selection_threshold = 60
        
        # Candidate selection decision
        if match_percentage >= selection_threshold:
            selection_status = "SELECTED"
        else:
            selection_status = "NOT SELECTED"
        
        
        print("\nCandidate Name:", candidate_name)
        print("Job Title:", job_requirements.job_title or "Not specified")
        
        print("\n---------- CATEGORY SCORES ----------\n")
        
        for category, score in score_result["category_scores"].items():
        
            if score is None:
                print(f"{category.replace('_', ' ').title()}: Not applicable")
            else:
                print(f"{category.replace('_', ' ').title()}: {score} points")
        
        
        print("\nTotal Applicable Weight:", score_result["total_weight"])
        
        print("\n----------------------------------------")
        print("MATCH PERCENTAGE:", str(match_percentage) + "%")
        print("SELECTION THRESHOLD:", str(selection_threshold) + "%")
        print("----------------------------------------")
        
        print("\n========== FINAL SELECTION DECISION ==========\n")
        
        print("Candidate:", candidate_name)
        print("CV Status:", selection_status)
        
        print("\n========================================")
        print("             SCREENING COMPLETED")
        print("========================================\n")

    # ==============================================
    # STEP 10: ERROR HANDLING
    # ==============================================

    except Exception as error:

        print("\n========== APPLICATION ERROR ==========\n")

        print("An error occurred while processing the application:")
        print(error)

        print("\nPlease check the error and try again.")
