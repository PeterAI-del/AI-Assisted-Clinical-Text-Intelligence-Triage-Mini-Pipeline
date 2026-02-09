import pandas as pd
import os

ICD_MAP = {
    "diabetes": "E11",
    "hypertension": "I10",
    "asthma": "J45",
    "pneumonia": "J18",
    "fracture": "S52",
    "infection": "A49",
    "chest pain": "R07",
    "heart failure": "I50",
    "unknown": "R69"
}


def map_icd(diagnosis):
    codes = []
    for d in diagnosis.split(","):
        d = d.strip()
        if d in ICD_MAP:
            codes.append(ICD_MAP[d])
    return ",".join(codes) if codes else "R69"


def run_icd_mapping(input_path, output_path):
    print("Running ICD mapping...")

    df = pd.read_csv(input_path)
    df['icd_codes'] = df['diagnosis'].apply(map_icd)

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)

    print(f"ICD mapping complete: {output_path}")
