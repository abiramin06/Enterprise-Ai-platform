Enterprise AI Customer Intelligence & Operations Platform

An end-to-end AI-powered platform designed to analyze customer data, predict customer churn, estimate monthly customer charges, segment customers, and support business operations using AI and machine learning.

Project Overview

This project combines data engineering, machine learning, NLP, LLMs, Retrieval-Augmented Generation (RAG), AI agents, and API development to build an intelligent customer operations platform.

Technology Stack

- Programming: Python
- Data Processing: Pandas, NumPy
- Visualization: Matplotlib
- Machine Learning: Scikit-learn
- Classification: Logistic Regression, Random Forest
- Regression: Linear Regression, Random Forest Regressor
- Clustering: K-Means
- API Development: FastAPI
- Testing: Pytest
- Model Persistence: Joblib

Project Structure

Enterprise-Ai-platform/
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── external/
│
├── notebooks/
├── src/
│   ├── ingestion/
│   ├── analytics/
│   ├── ml/
│   ├── nlp/
│   ├── document_ai/
│   ├── rag/
│   ├── agent/
│   ├── database/
│   └── api/
│
├── models/
├── vector_store/
├── reports/
│   ├── charts/
│   └── evaluations/
│
├── frontend/
├── tests/
├── config/
├── requirements.txt
├── README.md
├── .env.example
└── .gitignore

Day 1 – Data Engineering and Exploratory Data Analysis

Completed Tasks

- Implemented CSV, Excel, and JSON data loading.
- Developed data cleaning and preprocessing functionality.
- Integrated external API data using REST API requests.
- Implemented customer data integration using joins.
- Developed data aggregation modules.
- Generated five EDA visualizations.
- Generated an exploratory data analysis report.

EDA Visualizations

- Customers by city
- Age distribution
- Revenue distribution
- Revenue by city
- Age vs. revenue

Day 2 – Machine Learning

Dataset

IBM Telco Customer Churn Dataset

- Total records: 7,043
- Total columns: 21
- Churn = Yes: 1,869
- Churn = No: 5,174

1. Data Preprocessing

- Inspected dataset structure and data types.
- Converted "TotalCharges" into numeric format.
- Handled 11 blank values using median imputation.
- Separated features and target variables.

2. Customer Churn Classification

Implemented and compared:

- Logistic Regression
- Random Forest Classifier

Best Model: Logistic Regression

Metric| Result
Accuracy| 73.81%
Precision| 50.43%
Recall| 78.34%
F1-score| 61.36%
ROC-AUC| 84.13%

3. Revenue Prediction

Predicted "MonthlyCharges" as a monthly revenue proxy.

Implemented and compared:

- Linear Regression
- Random Forest Regressor

Best Model: Linear Regression

Metric| Result
MAE| 0.7900
RMSE| 1.0517
R² Score| 0.9988

4. Customer Segmentation

Applied K-Means clustering using:

- Tenure
- MonthlyCharges
- TotalCharges

Results:

- Number of clusters: 4
- Silhouette score: 0.4720
- Total customers segmented: 7,043

5. Saved Models

models/
├── churn_model.joblib
├── revenue_model.joblib
├── customer_segmentation.joblib
└── segmentation_scaler.joblib

6. Evaluation and Testing

- Compared classification and regression models.
- Evaluated clustering performance.
- Saved ML evaluation results in JSON format.
- Executed the complete automated test suite.

Test Results: 20 Passed, 0 Failed

Installation and Setup

1. Clone the repository

git clone <your-repository-url>
cd Enterprise-Ai-platform

2. Create a virtual environment

python -m venv venv

3. Activate the environment

Windows PowerShell:

.\venv\Scripts\Activate.ps1

4. Install dependencies

pip install -r requirements.txt

Running the Project

Run EDA

python run_eda.py

Run Churn Classification

python -m src.ml.churn_model

Run Revenue Prediction

python -m src.ml.revenue_model

Run Customer Segmentation

python -m src.ml.customer_segmentation

Run ML Evaluation Report

python -m src.ml.save_evaluation_report

Run Tests

python -m pytest -v

Current Project Status

Phase| Status
Day 1 – Data Engineering and EDA| Completed
Day 2 – Machine Learning| Completed
Day 3 – NLP and LLM Document Intelligence| Pending
Day 4 – RAG and AI Agents| Pending
Day 5 – API, UI, Integration and Final Testing| Pending

Future Development

The upcoming development phases will include:

- NLP-based customer support ticket classification.
- LLM-powered document analysis.
- Hybrid Retrieval-Augmented Generation.
- ReAct-based AI operations agent.
- FastAPI endpoints and frontend integration.
- End-to-end testing and project documentation.

---

Project: Enterprise AI Customer Intelligence & Operations Platform

Status: Under Development