
from pathlib import Path


def read_job_description(file_path):

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(
            f"Job Description file not found: {path}"
        )

    jd_text = path.read_text(encoding="utf-8")

    if not jd_text.strip():
        raise ValueError("Job Description file is empty!")

    return jd_text
