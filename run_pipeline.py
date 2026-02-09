from src.ingestion import run_ingestion
from src.preprocessing import run_preprocessing
from src.extraction import run_extraction
from src.icd_mapping import run_icd_mapping
from src.utils import run_admin_simulation
from src.triage_model import run_triage_model


def main():
    # Paths
    raw = "data/raw/medical_transcriptions.csv"
    cleaned = "data/processed/cleaned_notes.csv"
    preprocessed = "data/processed/preprocessed_notes.csv"
    extracted = "data/processed/diagnosis_extracted.csv"
    structured = "data/outputs/structured_dataset.csv"
    admin = "data/outputs/admin_dataset.csv"
    triage = "data/outputs/triage_predictions.csv"
    model = "models/triage_classifier.pkl"

    # Pipeline steps
    run_ingestion(raw, cleaned)
    run_preprocessing(cleaned, preprocessed)
    run_extraction(preprocessed, extracted)
    run_icd_mapping(extracted, structured)
    run_admin_simulation(structured, admin)
    run_triage_model(admin, model, triage)

    print("\nPipeline completed successfully.")


if __name__ == "__main__":
    main()
