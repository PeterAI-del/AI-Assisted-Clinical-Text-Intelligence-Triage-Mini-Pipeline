import pandas as pd
import os

# Simple rule-based diagnosis keywords
DIAGNOSIS_KEYWORDS = [
    "diabetes",
    "hypertension",
    "asthma",
    "pneumonia",
    "fracture",
    "infection",
    "chest pain",
    "heart failure"
]


def extract_diagnosis(text):
    found = [d for d in DIAGNOSIS_KEYWORDS if d in text]
    return ",".join(found) if found else "unknown"


def run_extraction(input_path, output_path):
    print("Running diagnosis extraction...")

    df = pd.read_csv(input_path)
    df['diagnosis'] = df['cleaned_text'].apply(extract_diagnosis)

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)

    print(f"Extraction complete: {output_path}")
