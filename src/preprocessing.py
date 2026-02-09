import pandas as pd
import re
import os


def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-z0-9\s]', ' ', text)
    text = re.sub(r'\s+', ' ', text)
    return text.strip()


def run_preprocessing(input_path, output_path):
    print("Running preprocessing...")

    df = pd.read_csv(input_path)
    df['cleaned_text'] = df['transcription'].astype(str).apply(clean_text)

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)

    print(f"Preprocessing complete: {output_path}")
