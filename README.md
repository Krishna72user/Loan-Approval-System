# Loan Approval System

## Overview

This project is a **Loan Approval System** built using **classical machine learning**. The system predicts whether a loan application should be **Approved** or **Rejected** based on applicant and financial features.

The project uses **scikit-learn Pipelines** to handle preprocessing and model training together, which helps prevent **data leakage** and makes deployment easier.

---

## Problem Statement

Financial institutions receive many loan applications. Manually checking each application is slow and error‑prone. This system automates the decision process using historical data and machine learning.

**Task:** Binary Classification

* `1` → Loan Approved
* `0` → Loan Rejected

---

## Tech Stack

* Python 3
* NumPy
* Pandas
* Scikit-learn
* Streamlit (for deployment)
* Joblib / Pickle (for model saving)

---

## Machine Learning Approach

### Model Type

* Gaussian Naive Bayes (primary)
* Other models can be added easily (Logistic Regression, Decision Tree, etc.)

### Preprocessing

Handled using **sklearn Pipeline**:

* Missing value imputation

  * Numerical: mean / median
  * Categorical: most frequent
* Encoding of categorical variables
* Feature scaling 

---

## Evaluation Metrics

Because loan approval is a **risk‑sensitive problem**, accuracy alone is not enough.

Main metrics used:

* Precision
* Recall
* F1‑Score

> **Focus:** High precision to avoid approval to defaulters .

---

## Project Structure

```
Loan-Approval-System/
│
├── data/
│   └── loan_approval_data.csv
│
├── notebooks/
│   └── notebook.ipynb
│
├── model/
│   └── model.joblib
│
├── app/
│   ├── app.py          # Streamlit application
│   └── utils/
│       ├── __init__.py
│       ├── inference.py
│       └── load_model.py
│
├── .gitignore
├── requirements.txt
└── README.md
```

---

## How to Run the Project

### 1. Clone the Repository

```bash
git clone https://github.com/Krishna72user/Loan-Approval-System.git
cd Loan-Approval-System
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the Streamlit App

```bash
streamlit run app/app.py
```

---

## Model Loading and Prediction

The trained **sklearn pipeline** is saved as a single file.

Example:

```python
import joblib

model = joblib.load("model/model.joblib")
prediction = model.predict(input_data)
```

This ensures preprocessing and prediction happen together.

---

## Key Concepts Used

* Supervised Learning
* Binary Classification
* Bias‑Variance Tradeoff
* Cross‑Validation
* Hyperparameter Tuning
* Pipeline to prevent data leakage

---

## Future Improvements

* Add more advanced models
* Handle class imbalance using SMOTE
* Add probability‑based decision thresholds
* Improve UI in Streamlit
* Add model monitoring

---

## Author

**Krishna**

---

## License

This project is for educational purposes.
