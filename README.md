# AI Legal Document Analysis & Risk Detection System

A local, end-to-end academic application for uploading contracts, extracting and segmenting clauses, classifying clauses with a genuine scikit-learn baseline, identifying potentially concerning provisions using explainable rules, and exporting review reports.

> **Not legal advice:** the system assists human review only. It does not determine legal enforceability or replace a qualified legal professional.

## Features

- PDF, DOCX, and TXT document upload with size/type/empty-file validation
- PDF page-aware text extraction and clear scanned-PDF/OCR guidance
- Paragraph and heading-aware clause segmentation with IDs, offsets, and section titles
- Reproducible TF-IDF word/character n-gram + Linear SVM baseline
- Document-level train/validation/test splits to reduce clause leakage
- Optional advanced transformer configuration (not downloaded automatically)
- Transparent risk rules for liability, indemnification, renewal, termination, and missing provisions
- Streamlit dashboard, upload/analyze, clause explorer, risk analysis, evaluation, and history pages
- SQLite analysis metadata and report history
- PDF, JSON, and CSV report exports
- Unit and end-to-end workflow tests

## Architecture

```mermaid
flowchart LR
  U[User Upload] --> V[Validation]
  V --> E[PDF / DOCX / TXT Extractor]
  E --> S[Clause Segmenter]
  S --> M[Baseline ML Classifier]
  S --> R[Explainable Risk Engine]
  M --> X[Structured Report]
  R --> X
  X --> UI[Streamlit Pages]
  X --> DB[(SQLite History)]
  X --> O[PDF / JSON / CSV Exports]
```

Main modules:

- `src/document/` — extraction and segmentation
- `src/data/` — CUAD loading and preprocessing
- `src/ml/` — training, prediction, evaluation, registry
- `src/risk/` — explainable risk rules and detection
- `src/reports/` — export implementations
- `src/database/` — local SQLite history
- `pages/` — Streamlit multipage interface

## Dataset

The primary dataset is [CUAD](https://github.com/TheAtticusProject/cuad) / [Hugging Face](https://huggingface.co/datasets/theatticusproject/cuad). Download the official JSON under `data/raw/` and inspect its SQuAD-style `data[].paragraphs[].context/qas.answers` structure. The loader in `src/data/dataset_loader.py` preserves document identifiers, original answer text, category labels derived from CUAD questions, and answer offsets.

A clearly marked sample dataset is supplied in `data/sample/sample_clauses.json` for development only. It must not be used to claim real model performance.

## Installation

Python 3.11+ is recommended.

### Windows PowerShell

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Linux/macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Optional OCR: install Tesseract OCR and add OCR integration before processing scanned PDFs. The application reports when OCR may be necessary and does not silently accept empty extracted text.

## Prepare and Train

Train with the development sample:

```powershell
.\.venv\Scripts\python.exe src\ml\train.py data\sample\sample_clauses.json --sample
```

Train with official CUAD JSON:

```powershell
.\.venv\Scripts\python.exe src\ml\train.py data\raw\CUADv1.json
```

Linux/macOS use `python src/ml/train.py ...`. Training saves `models/trained/baseline.joblib`, split records, and evaluation output when requested through the evaluation page.

The baseline uses a scikit-learn `FeatureUnion` of word (1–2 grams) and character (3–5 grams) TF-IDF features with `LinearSVC`. Documents are split before creating train, validation, and test sets so clauses from one contract do not leak across splits. There is no fabricated metric. The evaluation page displays only actual test-set results after training.

## Run the Application

Windows:

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Linux/macOS:

```bash
.venv/bin/python -m streamlit run app.py
```

Open the URL printed by Streamlit (normally `http://localhost:8501`).

## Testing

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

Linux/macOS:

```bash
python -m pytest -q
```

## Privacy

Contracts are processed locally by default. Temporary extraction files are deleted after use. The application does not make external API calls or store uploaded document text in SQLite unless a report containing analysis metadata and findings is saved. The SQLite database stores report JSON for history so it can be reopened. Do not upload contracts to a deployment without reviewing hosting and retention controls.

## Advanced Model

`ADVANCED_TRANSFORMER_ENABLED` is disabled by default. Future integration should use a suitable legal-domain pretrained model and introduce explicit opt-in, CPU/GPU requirements, and offline/model-cache controls. CPU inference is possible for small batches but slow; GPU support is recommended for training and batch processing.

## Limitations

- ML quality depends on official CUAD availability and sufficient real training data.
- Missing-clause detection is conservative and only reports a possible gap.
- PDF layout fidelity and scanned-document OCR vary by source.
- The baseline may mark unknown clauses as uncertain.
- This project is not validated for legal-practice use.

## Future Enhancements

The following enhancements are planned to improve the accuracy, scalability, usability, and intelligence of the AI Legal Document Analysis & Risk Detection System.

### 1. Advanced Legal NLP Models
- Integrate Legal-BERT or other legal-domain transformer models for improved clause classification and contextual understanding.
- Experiment with Longformer or other long-context models to analyze lengthy legal contracts.
- Compare transformer-based models against the existing TF-IDF + Linear SVM baseline using precision, recall, and F1-score.

### 2. Retrieval-Augmented Generation (RAG)
- Implement a Retrieval-Augmented Generation (RAG) pipeline to retrieve relevant clauses and supporting legal references.
- Use vector embeddings and semantic search to identify similar clauses across contracts.
- Generate evidence-grounded explanations with references to the original document.
- Reduce unsupported responses by restricting generated explanations to retrieved contract content.

### 3. Explainable AI (XAI)
- Integrate explainability techniques such as SHAP or LIME where appropriate.
- Highlight important words and phrases that influence clause classification.
- Provide transparent explanations for risk predictions and classification confidence.
- Improve user trust by showing the evidence behind each model prediction.

### 4. Improved Risk Detection
- Develop context-aware risk scoring instead of relying only on predefined rules.
- Detect contradictory, ambiguous, and unusually broad contractual provisions.
- Improve missing-clause detection using semantic similarity and clause-level context.
- Introduce configurable risk policies for different contract types, including NDAs, employment agreements, and service contracts.

### 5. Advanced Document Processing
- Integrate OCR using Tesseract for scanned PDF documents.
- Improve extraction of tables, headings, numbered clauses, and complex document layouts.
- Preserve clause locations, page references, and document structure more accurately.
- Support additional formats such as RTF and HTML.

### 6. Contract Comparison and Version Tracking
- Compare two versions of a contract and identify added, removed, or modified clauses.
- Highlight changes in contractual obligations and risk levels.
- Generate a structured contract change report.
- Track changes in risk findings across document versions.

### 7. Interactive Legal Review Assistant
- Introduce a conversational interface for asking questions about uploaded contracts.
- Support questions such as:
  - What are the termination conditions?
  - Which clauses contain liability obligations?
  - Are there any potentially concerning renewal provisions?
- Provide answers with references to the relevant clause and page.
- Keep the assistant focused on contract understanding and human review rather than legal advice.

### 8. Model Optimization and Deployment
- Optimize inference using model caching, batch processing, and efficient preprocessing.
- Introduce model versioning and reproducible experiment tracking.
- Containerize the application using Docker.
- Add CI/CD workflows using GitHub Actions for automated testing and code quality checks.
- Explore deployment options for secure internal use while maintaining document privacy.

### 9. Human-in-the-Loop Learning
- Allow reviewers to correct clause classifications and risk findings.
- Store feedback separately from original contract data.
- Use validated reviewer feedback to improve future model training.
- Evaluate model performance on corrected and newly annotated examples.

### 10. Security and Privacy Improvements
- Add optional password-protected access for locally hosted deployments.
- Implement encrypted storage for saved reports.
- Introduce configurable data retention and automatic deletion policies.
- Add audit logs for document processing and report access.
- Provide secure document handling for confidential contracts.

These enhancements will progressively transform the application into a more accurate, explainable, and privacy-conscious contract review assistant.
## Screenshots

Place application screenshots in `docs/screenshots/` and add them here after local verification.

## Disclaimer

This software provides automated document analysis for academic and human-review purposes only. It does not provide legal advice or guarantee completeness or correctness. Consult a qualified legal professional for legal decisions.
