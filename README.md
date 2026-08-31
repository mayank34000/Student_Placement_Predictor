# Student Placement Predictor (PlacementAI)

PlacementAI is a SaaS-grade web application built with Python (Flask) and Machine Learning (Scikit-Learn). It evaluates a student's academic performance, technical skills, practical experience, and study routine to estimate placement likelihood and probability.

The underlying model (`model.pkl`) and preprocessor (`preprocessor.pkl`) were trained and exported from a Jupyter Notebook pipeline and are loaded at startup for fast, real-time predictions.

---

## Features

- **Monochromatic Premium SaaS UI**: Clean dark-toned interface with smooth section navigation (Home, Predictor, About Model).
- **ML-Powered Analysis**: Preprocesses form inputs using fitted scalers and one-hot encoding before passing to the classifier.
- **Real-Time Probability Meter**: Displays model prediction confidence score and likelihood status ("Likely to be Placed" / "Likely Not Placed").
- **Robust Input Validation**: Strict validation for range bounds, required numeric values, and valid category selections with clear UI alerts.
- **Responsive & Accessible**: Optimized for desktop, tablet, and mobile devices with focus state management and semantic HTML.

---

## Tech Stack

- **Backend**: Python 3, Flask, Joblib
- **Machine Learning**: Scikit-Learn, Pandas, NumPy, Imbalanced-Learn
- **Frontend**: HTML5, CSS3 (Vanilla CSS variables), JavaScript (Vanilla ES6)

---

## Project Structure

```text
Student-Placement-Predictor/
│
├── app.py                      # Flask web server & prediction logic
├── model.pkl                   # Trained ML classification model
├── preprocessor.pkl            # Preprocessing transformers & scalers
├── requirements.txt            # Python dependencies
├── vercel.json                 # Vercel deployment configuration
├── .gitignore                  # Git ignore file
├── README.md                   # Project documentation
│
├── static/
│   ├── css/
│   │   └── style.css           # Modern monochromatic stylesheet
│   ├── js/
│   │   └── script.js           # Section navigation & form interactions
│   └── assets/
│       └── favicon.svg         # Application icon
│
├── templates/
│   ├── index.html              # Main application single-page view
│   └── error.html              # Custom 404 / 500 error page
│
└── notebooks/
    ├── Student_Placement_Predictor.ipynb       # ML model training notebook
    ├── indian_engineering_student_placement.csv # Raw student placement dataset
    └── placement_targets.csv                   # Target values dataset
```

---

## Getting Started

### Prerequisites

Ensure Python 3.8+ is installed on your system.

### Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/Student-Placement-Predictor.git
   cd Student-Placement-Predictor
   ```

2. Create and activate a virtual environment (optional but recommended):
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

---

## Running the Application

Start the Flask development server:

```bash
python app.py
```

Open your browser and navigate to:
[http://127.0.0.1:5000](http://127.0.0.1:5000)

---

## Model & Artifact Details

- `model.pkl`: Saved classification model trained on student placement indicators.
- `preprocessor.pkl`: Preprocessing pipeline containing feature scalers (`effort_scaler`, `coding_scaler`), categorical mappings, and expected feature column ordering.
- **Important**: Both `.pkl` files must remain in the root directory alongside `app.py` for inference to function properly.

---

## License & Notes

This project is created for educational and portfolio presentation purposes. Predictions are model estimates based on input parameters and should be treated as guidance rather than guaranteed career outcomes.
