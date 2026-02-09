import pandas as pd
import os


def simulate_admin_actions(df):
    def action_rule(diagnosis):
        if "chest pain" in diagnosis or "heart failure" in diagnosis:
            return "urgent referral"
        elif "fracture" in diagnosis:
            return "x-ray"
        elif diagnosis == "unknown":
            return "review"
        else:
            return "routine follow-up"

    df['action'] = df['diagnosis'].apply(action_rule)
    return df


def run_admin_simulation(input_path, output_path):
    print("Running administrative simulation...")

    df = pd.read_csv(input_path)
    df = simulate_admin_actions(df)

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)

    print(f"Admin dataset created: {output_path}")
