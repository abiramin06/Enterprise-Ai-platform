Enterprise AI Customer Intelligence & Operations Platform

An end-to-end AI-powered platform that combines data engineering, machine learning, natural language processing, document intelligence, Retrieval-Augmented Generation (RAG), and AI agents to support customer intelligence and business operations.

1. Project Overview

The platform is designed to analyze customer data, predict customer churn, estimate monthly customer charges, segment customers, classify support tickets, analyze business documents, retrieve relevant information, and assist business operations through an AI-powered agent.

The project brings together data processing, predictive analytics, NLP, LLM integration, hybrid search, human-in-the-loop approval, and REST API development.

2. Technology Stack

Area| Technologies
Programming| Python
Data Processing| Pandas, NumPy
Visualization| Matplotlib, Seaborn
Machine Learning| Scikit-learn, XGBoost
NLP| NLTK, spaCy, Transformers
Deep Learning| PyTorch
LLM Integration| OpenAI-compatible APIs, Google Gemini
RAG| LangChain, BM25, Sentence Transformers, RAGAS
Document Processing| PyMuPDF, PyPDF, python-docx
Vector Search| Qdrant
API Development| FastAPI, Pydantic, Uvicorn
Database Support| SQLAlchemy, PostgreSQL, pgvector
Security and Reliability| API key authentication, SlowAPI, Tenacity
Testing| Pytest, HTTPX
Model Persistence| Joblib

3. Project Structure

Enterprise-Ai-platform/
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── external/
│
├── frontend/
├── models/
├── notebooks/
├── reports/
├── scripts/
├── vector_store/
│
├── src/
│   ├── agent/
│   ├── analytics/
│   ├── api/
│   ├── database/
│   ├── document_ai/
│   ├── ingestion/
│   ├── ml/
│   ├── nlp/
│   └── rag/
│
├── tests/
├── .env
├── .env.example
├── .gitignore
├── check_environment.py
├── requirements.txt
├── run_eda.py
└── README.md

4. Implementation Phases

Day 1 – Data Engineering and Exploratory Data Analysis

- Implemented CSV, Excel, and JSON data loading.
- Developed data cleaning and preprocessing functionality.
- Integrated external API data.
- Implemented customer data integration using joins.
- Developed data aggregation modules.
- Generated five EDA visualizations.
- Generated an EDA report.

EDA visualizations:

- Customers by city
- Age distribution
- Revenue distribution
- Revenue by city
- Age vs. revenue

Day 2 – Machine Learning

Dataset: IBM Telco Customer Churn Dataset

- Records: 7,043
- Columns: 21

Customer Churn Classification

Implemented and compared Logistic Regression and Random Forest classifiers.

Best model: Logistic Regression

Metric| Result
Accuracy| 73.81%
Precision| 50.43%
Recall| 78.34%
F1-score| 61.36%
ROC-AUC| 84.13%

Revenue Prediction

Predicted MonthlyCharges as a monthly revenue proxy.

Best model: Linear Regression

Metric| Result
MAE| 0.7900
RMSE| 1.0517
R² Score| 0.9988

Customer Segmentation

Applied K-Means clustering using:

- Tenure
- MonthlyCharges
- TotalCharges

Results:

- Number of clusters: 4
- Silhouette score: 0.4720
- Customers segmented: 7,043

Day 3 – NLP and Document Intelligence

- Created and processed customer support ticket datasets.
- Implemented support ticket classification.
- Developed a sentiment analysis model.
- Developed a ticket priority prediction model.
- Implemented document loading and analysis.
- Integrated LLM-based document intelligence.
- Tested document question-answering functionality.

Saved NLP models:

- "ticket_classifier.joblib"
- "sentiment_model.joblib"
- "ticket_priority_model.joblib"

Day 4 – RAG and AI Operations Agent

Hybrid Retrieval-Augmented Generation

- Implemented document ingestion and text chunking.
- Processed multiple document formats.
- Implemented vector-based retrieval.
- Integrated BM25 keyword retrieval.
- Implemented hybrid retrieval and result ranking.
- Added reranking and query enhancement.
- Implemented cited question answering.
- Evaluated retrieval and answer quality.

AI Operations Agent

..:
- Developed a tool-based business operations agent.
- Integrated business tools for customer and support operations.
- Implemented conversation memory.
- Added execution limits and security checks.
- Implemented human-in-the-loop approval.
- Added approval and rejection workflows.
- Implemented audit logging.

Day 5 – API Integration and Testing

Developed the backend using FastAPI.

Implemented API functionality for:

- Health checks
- Customer churn prediction
- Support ticket classification
- Document analysis
- RAG search and question answering
- AI agent execution
- Approval and rejection of pending actions
- Sentiment prediction
- Ticket priority prediction

API security and reliability

- API key authentication using "X-API-Key".
- Request rate limiting.
- Input validation using Pydantic.
- Error handling.

5. Saved Machine Learning Models

models/
├── churn_model.joblib
├── revenue_model.joblib
├── customer_segmentation.joblib
├── segmentation_scaler.joblib
├── ticket_classifier.joblib
├── sentiment_model.joblib
└── ticket_priority_model.joblib

6. Installation and Setup

Prerequisites

- Python
- pip
- API credentials for the configured LLM providers

Step 1 – Clone the repository

git clone <your-repository-url>
cd Enterprise-Ai-platform

Step 2 – Create a virtual environment

python -m venv venv

Step 3 – Activate the environment

Windows PowerShell:

.\venv\Scripts\Activate.ps1

Step 4 – Install dependencies

pip install -r requirements.txt

Step 5 – Configure environment variables

Copy ".env.example" to ".env" and configure the required API credentials and application settings.

Do not commit ".env" or expose API keys in source control.

7. Running the Project

Run Exploratory Data Analysis

python run_eda.py

Start the FastAPI application

uvicorn src.api.main:app --reload

Open the interactive API documentation at:

http://127.0.0.1:8000/docs

Run the automated tests

python -m pytest -v

8. Testing Results

The complete automated test suite was executed successfully.

Latest verified result: 45 passed.

The test suite covers data processing, document handling, ML functionality, API-related functionality, sentiment prediction, and agent approval workflows.

9. Current Project Status

Phase| Status
Day 1 – Data Engineering and EDA| Completed
Day 2 – Machine Learning| Completed
Day 3 – NLP and Document Intelligence| Completed
Day 4 – RAG and AI Operations Agent| Completed
Day 5 – API Integration and Testing| Completed

10. Future Improvements

- Expand and improve training datasets.
- Improve model evaluation using additional real-world data.
- Enhance frontend integration.
- Add more business operations tools.
- Improve monitoring and production deployment.
- Extend automated testing and evaluation.

---

Project: Enterprise AI Customer Intelligence & Operations Platform

Status: Core implementation completed; further improvements and deployment can be added.