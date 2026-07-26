# Student Placement Predictor using Machine Learning

## Overview

This project predicts whether an engineering student is likely to be placed based on academic performance, technical skills, internships, certifications, and other relevant factors.

The goal of this project was not only to build a prediction model but also to follow a complete machine learning workflow, including data preprocessing, feature engineering, model training, evaluation, and hyperparameter tuning.

---

## Problem Statement

Campus placements depend on several factors such as CGPA, coding skills, internships, projects, and aptitude. Identifying students who may require additional support can help educational institutions improve placement outcomes.

This project uses machine learning algorithms to classify students as **Placed** or **Not Placed** using historical placement data.

---

## Dataset

The project uses two datasets:

* `indian_engineering_student_placement.csv`
* `placement_targets.csv`

Both datasets are merged using the `Student_ID` column before preprocessing.

---

## Project Workflow

### 1. Data Preprocessing

* Merged both datasets
* Handled missing values using `SimpleImputer`
* Encoded categorical features using One-Hot Encoding and Ordinal Encoding
* Removed unnecessary and highly correlated features

### 2. Feature Engineering

Two new features were created:

* **total_study** (combining attendance and study hours)
* **coding_score** (combining coding skills, projects, and hackathons)

These engineered features were used to improve the learning process.

### 3. Handling Class Imbalance

The dataset contained an imbalance between placed and not placed students.

To address this issue, **SMOTE (Synthetic Minority Oversampling Technique)** was applied on the training data before model training.

---

## Machine Learning Models

The following classification models were implemented and compared:

* Logistic Regression
* Decision Tree Classifier
* Random Forest Classifier

The Random Forest model was further optimized using **GridSearchCV**.

---

## Model Evaluation

The models were evaluated using:

* Accuracy
* Precision
* Recall
* F1 Score
* ROC-AUC Score
* Confusion Matrix

The ROC Curve was used to compare the overall performance of all three models.

### ROC-AUC Scores

| Model               | ROC-AUC |
| ------------------- | ------: |
| Logistic Regression |   0.916 |
| Random Forest       |   0.903 |
| Decision Tree       |   0.866 |

Among the baseline models, Logistic Regression achieved the highest ROC-AUC score.

---

## Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Seaborn
* Scikit-learn
* Imbalanced-learn (SMOTE)
* Jupyter Notebook

---

## Project Structure

```text
Student_Placement_Predictor/
│
├── Student_Placement_Predictor.ipynb
├── indian_engineering_student_placement.csv
├── placement_targets.csv
├── requirements.txt
└── README.md
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/mayank34000/Student_Placement_Predictor.git
```

Install the required libraries:

```bash
pip install -r requirements.txt
```

Launch Jupyter Notebook:

```bash
jupyter notebook
```

Open the notebook and run all cells in sequence.

---

## Future Improvements

Some possible improvements include:

* Deploying the model using Streamlit
* Adding more features to improve prediction accuracy
* Experimenting with advanced ensemble models such as XGBoost
* Building a web interface for real-time predictions

---

## Author

**Mayank Jindal**

B.E. Computer Science Engineering (AI & Machine Learning)

Chitkara University
