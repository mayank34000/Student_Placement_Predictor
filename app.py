from pathlib import Path

import joblib
import pandas as pd
from flask import Flask, render_template, request


BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "model.pkl"
PREPROCESSOR_PATH = BASE_DIR / "preprocessor.pkl"

BRANCH_OPTIONS = ["CSE", "ECE", "IT", "ME", "CE"]
YES_NO_OPTIONS = ["Yes", "No"]

FIELD_GROUPS = [
    {
        "title": "Academic Information",
        "description": "Core academic indicators used by the placement model.",
        "fields": [
            {"name": "cgpa", "label": "CGPA", "type": "number", "min": 0.0, "max": 10.0, "step": 0.01},
            {"name": "backlogs", "label": "Backlogs", "type": "number", "min": 0, "max": 20, "step": 1},
            {
                "name": "attendance_percentage",
                "label": "Attendance",
                "type": "range",
                "min": 0.0,
                "max": 100.0,
                "step": 0.1,
                "suffix": "%",
            },
        ],
    },
    {
        "title": "Skills",
        "description": "Self-rated technical and aptitude strength.",
        "fields": [
            {"name": "coding_skill_rating", "label": "Coding", "type": "select", "min": 1, "max": 5},
            {"name": "aptitude_skill_rating", "label": "Aptitude", "type": "select", "min": 1, "max": 5},
        ],
    },
    {
        "title": "Experience",
        "description": "Practical exposure through projects and activities.",
        "fields": [
            {"name": "projects_completed", "label": "Projects", "type": "number", "min": 0, "max": 50, "step": 1},
            {"name": "internships_completed", "label": "Internships", "type": "number", "min": 0, "max": 20, "step": 1},
            {"name": "hackathons_participated", "label": "Hackathons", "type": "number", "min": 0, "max": 30, "step": 1},
            {"name": "certifications_count", "label": "Certifications", "type": "number", "min": 0, "max": 30, "step": 1},
        ],
    },
    {
        "title": "Personal Routine",
        "description": "Study habits and background details.",
        "fields": [
            {
                "name": "study_hours_per_day",
                "label": "Study Hours per Day",
                "type": "range",
                "min": 0.0,
                "max": 24.0,
                "step": 0.1,
                "suffix": "hrs",
            },
            {"name": "branch", "label": "Branch", "type": "branch"},
            {"name": "part_time_job", "label": "Part-time Job", "type": "radio"},
        ],
    },
]

NUMERIC_FIELDS = {
    field["name"]: field
    for group in FIELD_GROUPS
    for field in group["fields"]
    if field["type"] in {"number", "range", "select"}
}


app = Flask(__name__)


def load_artifacts():
    if not MODEL_PATH.exists():
        raise FileNotFoundError("The saved model file is missing.")
    if not PREPROCESSOR_PATH.exists():
        raise FileNotFoundError("The saved preprocessor file is missing.")

    return joblib.load(MODEL_PATH), joblib.load(PREPROCESSOR_PATH)


try:
    model, preprocessor = load_artifacts()
    artifact_error = None
except Exception as exc:
    model = None
    preprocessor = None
    artifact_error = str(exc)


def get_form_value(form_data, field_name, default=""):
    return form_data.get(field_name, default)


def parse_number(form_data, field_name):
    value = form_data.get(field_name, "").strip()
    field_info = NUMERIC_FIELDS[field_name]

    if value == "":
        raise ValueError(f"{field_info['label']} is required.")

    try:
        number = float(value)
    except ValueError as exc:
        raise ValueError(f"{field_info['label']} must be a valid number.") from exc

    minimum = field_info["min"]
    maximum = field_info["max"]
    if number < minimum:
        raise ValueError(f"{field_info['label']} cannot be negative or below {minimum}.")
    if number > maximum:
        raise ValueError(f"{field_info['label']} cannot be greater than {maximum}.")

    return number


def validate_form(form_data):
    cleaned = {field: parse_number(form_data, field) for field in NUMERIC_FIELDS}

    branch = form_data.get("branch", "").strip()
    if branch not in BRANCH_OPTIONS:
        raise ValueError("Please choose a valid branch.")

    part_time_job = form_data.get("part_time_job", "").strip()
    if part_time_job not in YES_NO_OPTIONS:
        raise ValueError("Please choose whether the student has a part-time job.")

    cleaned["branch"] = branch
    cleaned["part_time_job"] = part_time_job
    return cleaned


def prepare_student_input(student_data):
    student_df = pd.DataFrame([student_data]).copy()

    student_df["part_time_job_Yes"] = (student_df["part_time_job"] == "Yes").astype(int)

    for branch_col in preprocessor["branch_features"]:
        branch_name = branch_col.replace("branch_", "")
        student_df[branch_col] = (student_df["branch"] == branch_name).astype(int)

    effort_scaled = preprocessor["effort_scaler"].transform(student_df[preprocessor["effort_cols"]])
    coding_scaled = preprocessor["coding_scaler"].transform(student_df[preprocessor["coding_cols"]])

    student_df["total_study"] = effort_scaled.mean(axis=1)
    student_df["coding_score"] = coding_scaled.mean(axis=1)

    return student_df.reindex(columns=preprocessor["model_features"], fill_value=0)


def predict_placement(form_data):
    if model is None or preprocessor is None:
        raise RuntimeError("Model files are not available. Please add model.pkl and preprocessor.pkl.")

    cleaned_input = validate_form(form_data)
    model_input = prepare_student_input(cleaned_input)

    prediction = model.predict(model_input)[0]
    probability = None
    if hasattr(model, "predict_proba"):
        probability = float(model.predict_proba(model_input)[0][1])

    return {
        "label": "Placed" if prediction == 1 else "Not Placed",
        "is_placed": bool(prediction == 1),
        "probability": probability,
        "feature_count": model_input.shape[1],
        "summary": (
            "This prediction is based on the student's academic profile, "
            "technical skill indicators, and experience signals."
        ),
    }


@app.context_processor
def template_helpers():
    return {"get_form_value": get_form_value}


@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    error = artifact_error

    if request.method == "POST" and artifact_error is None:
        try:
            result = predict_placement(request.form)
            error = None
        except ValueError as exc:
            error = str(exc)
        except RuntimeError as exc:
            error = str(exc)
        except Exception:
            error = "Something went wrong while making the prediction. Please try again."

    return render_template(
        "index.html",
        result=result,
        error=error,
        form=request.form,
        field_groups=FIELD_GROUPS,
        branch_options=BRANCH_OPTIONS,
        yes_no_options=YES_NO_OPTIONS,
    )


@app.errorhandler(404)
def not_found(error):
    return render_template(
        "error.html",
        title="Page Not Found",
        message="The page you are looking for does not exist.",
        status_code=404,
    ), 404


@app.errorhandler(500)
def internal_error(error):
    return render_template(
        "error.html",
        title="Application Error",
        message="The app ran into an unexpected issue. Please refresh and try again.",
        status_code=500,
    ), 500


if __name__ == "__main__":
    app.run(debug=False)
