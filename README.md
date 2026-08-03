# Student Placement Predictor

A polished Flask portfolio application built around a completed Jupyter Notebook machine learning project. The app loads the saved classifier and preprocessing artifacts, validates student inputs, and predicts whether a student is likely to be placed.

The notebook remains the source of the ML workflow. The Flask app only loads `model.pkl` and `preprocessor.pkl`; it does not retrain or change the model.

## Features

- Clean SaaS-style interface with grouped form sections
- Responsive layout for desktop and mobile
- Input validation for required fields, invalid numbers, percentages, and ranges
- User-friendly error handling for missing artifacts and prediction failures
- Result card with prediction, confidence, probability, and short explanation
- Saved model and preprocessor loaded once at app startup
- Custom CSS and favicon

## Application Workflow

1. User enters academic, skill, experience, and routine details.
2. Flask validates the submitted form data.
3. Saved preprocessing artifacts convert the form values into model-ready features.
4. `model.pkl` predicts placement status.
5. The app displays the prediction and probability in the result card.

## Technologies Used

- Python
- Flask
- Pandas
- scikit-learn
- imbalanced-learn
- Joblib
- HTML
- CSS

## Screenshots

Add screenshots before deployment:

- Desktop home page
- Desktop prediction result
- Mobile form view
- Invalid input message

## Installation

```bash
pip install -r requirements.txt
```

## Run Locally

```bash
python app.py
```

Open the local URL shown in the terminal:

```text
http://127.0.0.1:5000
```

## Project Structure

```text
Student_Placement_Predictor/
├── Student_Placement_Predictor.ipynb
├── model.pkl
├── preprocessor.pkl
├── app.py
├── requirements.txt
├── README.md
├── templates/
│   ├── index.html
│   └── error.html
└── static/
    ├── style.css
    └── favicon.svg
```

## Future Improvements

- Add deployment configuration for a hosting platform
- Add screenshots and a short demo GIF
- Add server-side logging for prediction failures
- Add automated tests for form validation and route behavior
- Add a simple model card explaining limitations and intended use

## Notes

This app is for portfolio and educational use. Prediction quality depends on the dataset and features used in the original notebook.
