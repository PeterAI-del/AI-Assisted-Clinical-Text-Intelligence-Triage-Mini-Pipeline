import pandas as pd
import os


def run_ingestion(input_path, output_path):
    print("Running ingestion...")

    df = pd.read_csv(input_path)

    # Keep only transcription column
    df = df[['transcription']].dropna()

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)

    print(f"Ingestion complete: {output_path}")
