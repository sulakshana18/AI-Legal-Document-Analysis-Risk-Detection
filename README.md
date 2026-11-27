# AI Legal Document Analysis & Risk Detection System

An AI-powered application that helps users review legal contracts by extracting important clauses, classifying them using machine learning, and identifying provisions that may need further attention.

The project combines Natural Language Processing (NLP), Machine Learning, and rule-based risk detection to make contract review more organized and efficient.

> **Disclaimer:** This project is developed for academic and educational purposes. It assists with document review but does not provide legal advice or replace a qualified legal professional.

## About the Project

Legal contracts often contain lengthy clauses, complex language, and important conditions that can be difficult to review manually.

The goal of this project is to simplify the initial contract review process by building an application that can analyze uploaded documents, identify relevant clauses, and highlight potentially concerning provisions.

The system uses a machine learning model to classify contract clauses and an explainable rule-based engine to identify possible risks. Each finding includes the original contract text so that users can review the evidence themselves.

## Features

- Upload legal contracts in PDF, DOCX, and TXT formats.
- Extract text from documents and preserve page information where available.
- Automatically divide contracts into meaningful clauses and sections.
- Classify clauses using a TF-IDF and Linear SVM machine learning model.
- Identify potentially concerning provisions related to liability, indemnification, renewal, and termination.
- Detect possible missing contractual provisions.
- Display clause-level predictions, confidence scores, and risk explanations.
- Explore clauses using search and category filters.
- View contract analysis through an interactive Streamlit dashboard.
- Save analysis history using a local SQLite database.
- Export analysis reports in PDF, JSON, and CSV formats.
- Evaluate model performance using precision, recall, and F1-score.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Machine Learning | Scikit-learn, Linear SVM |
| NLP | TF-IDF, N-grams, Text Preprocessing |
| Data Processing | Pandas, NumPy |
| Document Processing | PyMuPDF, python-docx |
| Frontend | Streamlit |
| Database | SQLite |
| Visualization | Plotly |
| Model Storage | Joblib |
| Testing | Pytest |

## Project Architecture

The application is organized into separate modules to keep document processing, machine learning, risk analysis, and reporting easy to maintain.

```text
AI-Legal-Document-Analysis/
│
├── app.py
├── requirements.txt
├── README.md
│
├── config/
├── data/
│   ├── raw/
│   ├── processed/
│   └── sample/
│
├── models/
│   ├── trained/
│   └── evaluation/
│
├── src/
│   ├── data/
│   ├── document/
│   ├── ml/
│   ├── risk/
│   ├── reports/
│   ├── database/
│   └── utils/
│
├── pages/
└── tests/
```

### How the system works

1. The user uploads a contract.
2. The application extracts the document text.
3. The extracted content is divided into individual clauses.
4. The trained machine learning model classifies the clauses.
5. The risk detection engine checks for potentially concerning provisions.
6. The application displays the results with supporting contract text.
7. The user can review and export the analysis report.

## Dataset

The project uses the **Contract Understanding Atticus Dataset (CUAD)** for contract clause extraction and classification.

- [CUAD GitHub Repository](https://github.com/TheAtticusProject/cuad)
- [CUAD Dataset on Hugging Face](https://huggingface.co/datasets/theatticusproject/cuad)

CUAD contains legal contracts with expert-annotated answers for different contractual provisions. The dataset is used to prepare labeled clause data for machine learning.

The data processing pipeline extracts the document text, clause annotations, category labels, and source offsets.

A small sample dataset is also included for development and testing. It is intended only for checking the application workflow and must not be used to report real model performance.

## Machine Learning Approach

The baseline model uses TF-IDF features with word and character n-grams, followed by a Linear Support Vector Machine (Linear SVM).

The word n-grams help identify meaningful phrases, while character n-grams can capture variations in legal terminology and wording.

The training pipeline includes:

- Data preprocessing and feature extraction
- Document-level train, validation, and test splitting
- Model training and prediction
- Evaluation using precision, recall, and F1-score
- Saving the trained model for later use

Documents are split before creating the clause-level training records to reduce data leakage between training and testing.

The project also includes an optional configuration for future transformer-based models such as Legal-BERT.

## Installation

Python 3.11 or later is recommended.

### Windows PowerShell

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Linux / macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Dataset Preparation and Training

Download the official CUAD dataset and place the JSON file inside the `data/raw/` directory.

Example:

```text
data/
└── raw/
    └── CUADv1.json
```

Train the model using the development sample:

```powershell
.\.venv\Scripts\python.exe src\ml\train.py data\sample\sample_clauses.json --sample
```

Train using the official CUAD dataset:

```powershell
.\.venv\Scripts\python.exe src\ml\train.py data\raw\CUADv1.json
```

For Linux or macOS:

```bash
python src/ml/train.py data/raw/CUADv1.json
```

The training pipeline saves the trained model and relevant evaluation artifacts in the `models/` directory.

Model performance should be reported only after training and evaluation on the actual dataset.

## Running the Application

### Windows

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py
```

### Linux / macOS

```bash
python -m streamlit run app.py
```

Once the application starts, open the local URL displayed in the terminal. By default, Streamlit uses:

```text
http://localhost:8501
```

## Testing

Run the automated test suite using:

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

Or on Linux and macOS:

```bash
python -m pytest -q
```

The tests cover document extraction, clause segmentation, risk detection, machine learning functionality, report generation, and the main application workflow.

## Privacy and Data Handling

The application is designed to process documents locally.

Uploaded contract contents are not sent to external APIs by default. Temporary extraction files are cleaned up after processing.

Analysis history is stored locally using SQLite. Saved reports may contain contract-related findings and extracted evidence, so the database should be treated as confidential.

For this reason, the application should be used with sample or authorized documents during development and testing.

## Limitations

- Model performance depends on the quality and availability of the training dataset.
- The baseline model may not correctly classify every contractual provision.
- Risk detection uses predefined rules and may miss risks that require deeper legal interpretation.
- Missing-clause detection can produce false positives.
- Scanned PDFs may require OCR before their contents can be analyzed.
- The system has not been validated for professional legal practice.

## Future Enhancements

I plan to improve the project further by exploring:

- Legal-BERT and other transformer-based models for better clause classification.
- Retrieval-Augmented Generation (RAG) for evidence-based contract explanations.
- Explainable AI techniques to understand model predictions.
- Contract comparison to identify changes between document versions.
- OCR support for scanned contracts.
- A conversational interface for asking questions about uploaded documents.
- Improved risk detection using semantic analysis.
- Docker-based deployment and automated testing with GitHub Actions.
- Human feedback to improve clause classification and risk detection.

## Screenshots

Screenshots of the application will be added here after completing local testing and verification.

## Disclaimer

This project is intended for academic learning and human-assisted document review only.

The results generated by the system may be incomplete or incorrect. The application does not provide legal advice, determine legal enforceability, or guarantee the identification of all contractual risks.

Users should consult a qualified legal professional before making decisions based on a contract.
