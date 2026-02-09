import pandas as pd
import os
import pickle
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression


def create_triage_label(action):
    if "urgent" in action:
        return "urgent"
    else:
        return "routine"


def run_triage_model(input_path, model_path, output_path):
    print("Running triage model...")

    df = pd.read_csv(input_path)
    df['triage'] = df['action'].apply(create_triage_label)

    # Features
    X_text = df['cleaned_text']
    y = df['triage']

    vectorizer = TfidfVectorizer(max_features=1000)
    X = vectorizer.fit_transform(X_text)

    model = LogisticRegression()
    model.fit(X, y)

    # Save model
    os.makedirs(os.path.dirname(model_path), exist_ok=True)
    with open(model_path, "wb") as f:
        pickle.dump((vectorizer, model), f)

    # Predictions
    preds = model.predict(X)
    df['predicted_triage'] = preds

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)

    print(f"Triage predictions saved: {output_path}")
    print(f"Model saved: {model_path}")
