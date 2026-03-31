import pandas as pd
import joblib

from config import DAILY_DATA_PATH, MODEL_PATH, OUTPUTS_DIR


def main() -> None:
    # -------------------------
    # Load daily features
    # -------------------------
    df = pd.read_csv(DAILY_DATA_PATH)
    print("Loaded daily data:", df.shape)

    # -------------------------
    # Encode categorical features
    # -------------------------
    df["Sex"] = df["Sex"].map({"male": 0, "female": 1})
    df["Embarked"] = df["Embarked"].map({"S": 0, "C": 1, "Q": 2})

    # -------------------------
    # Select feature columns
    # -------------------------
    FEATURE_COLUMNS = [
        "Pclass",
        "Sex",
        "Age",
        "Fare",
        "Parch",
        "SibSp",
        "family_size",
        "is_alone"
    ]

    X = df[FEATURE_COLUMNS]

    # -------------------------
    # Load model
    # -------------------------
    model = joblib.load(MODEL_PATH)

    # -------------------------
    # Predict
    # -------------------------
    df["prediction"] = model.predict(X)
    df["probability"] = model.predict_proba(X)[:, 1]

    # -------------------------
    # Save outputs
    # -------------------------
    OUTPUTS_DIR.mkdir(parents=True, exist_ok=True)

    df.to_csv(OUTPUTS_DIR / "predictions.csv", index=False)

    latest = df.iloc[-1]
    latest.to_json(OUTPUTS_DIR / "latest_passenger.json", indent=2)

    print("\nBatch inference completed.")
    print("Latest prediction:", latest["prediction"])


if __name__ == "__main__":
    main()