# AI-Assisted Clinical Text Intelligence & Triage Mini-Pipeline

This project demonstrates a unified natural language processing (NLP) and machine learning pipeline for extracting structured information from unstructured clinical text and predicting triage outcomes.

It is designed as a portfolio project supporting three NHS placement themes:

1. **AI & Data Engineering** – large-scale clinical text extraction  
2. **Clinical Data Science** – referral triage prediction  
3. **Digital Transformation** – automation of administrative workflows  

---

## Project Objectives

- Convert unstructured clinical notes into structured datasets
- Extract key clinical entities from free-text documents
- Simulate triage decisions using machine learning
- Demonstrate an end-to-end healthcare AI pipeline

---

## Dataset

This project uses the **Kaggle Medical Transcriptions dataset**, which contains real-world style clinical notes across multiple specialties.

The dataset simulates:

- Clinic letters
- Referral notes
- Administrative clinical documentation

---

## Project Structure


---

## Pipeline Overview

### Step 1 — Data Ingestion
Loads raw clinical notes from CSV.

**Output:**  
`data/raw/medical_transcriptions.csv`

---

### Step 2 — Text Preprocessing
- Lowercasing
- Noise removal
- Basic normalization

**Output:**  
`data/processed/cleaned_notes.csv`

---

### Step 3 — Clinical Entity Extraction
Extracts structured elements such as:
- Symptoms
- Diagnoses
- Medications
- Procedures

**Output:**  
`data/outputs/structured_dataset.csv`

---

### Step 4 — ICD Mapping (Prototype)
Maps extracted diagnoses to simplified ICD-style categories.

---

### Step 5 — Triage Model
Simulates referral triage decisions:
- Urgent vs routine
- Predicted clinic type

**Outputs:**
- `data/outputs/triage_predictions.csv`
- `models/triage_classifier.pkl`

---

## Installation

Clone the repository:

Install dependencies:


---

## Running the Full Pipeline

Single command:


This will:

1. Clean the clinical notes
2. Extract structured entities
3. Train a triage model
4. Generate predictions

---

## Expected Outputs

After running the pipeline:


---

## Technologies Used

- Python
- pandas
- NumPy
- scikit-learn
- NLP preprocessing
- Machine learning classification

---

## Clinical Relevance

This project demonstrates:

- Extraction of structured data from free-text clinical notes
- Automation of administrative workflows
- Triage decision support
- End-to-end healthcare AI pipeline design

---

## Future Extensions

- Transformer-based clinical NER
- LLM-assisted entity extraction
- Human-in-the-loop triage interface
- Real ICD-10 or SNOMED mapping
- Deployment as a web annotation tool

---

## Author

**Dolapo Peter Abikoye**  
MSc Artificial Intelligence & Data Science  
Medical Graduate – Healthcare AI Focus
