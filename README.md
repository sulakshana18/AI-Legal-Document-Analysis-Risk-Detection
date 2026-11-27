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

- Tesseract OCR and layout-aware PDF extraction
- Legal-BERT or Longformer training/evaluation
- Clause-level explanations and calibrated confidence
- Human-feedback retraining
- Authentication and encrypted persistence
- Versioned model registry

## Screenshots

Place application screenshots in `docs/screenshots/` and add them here after local verification.

## Disclaimer

This software provides automated document analysis for academic and human-review purposes only. It does not provide legal advice or guarantee completeness or correctness. Consult a qualified legal professional for legal decisions.
