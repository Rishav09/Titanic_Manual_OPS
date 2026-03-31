from pathlib import Path
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, confusion_matrix
import xgboost as xgb

from config import PROCESSED_DATA_PATH, MODEL_PATH



def main():
    # -------------------------
    # Load data
    # -------------------------
    df = pd.read_csv(PROCESSED_DATA_PATH)

    print("Data loaded:", df.shape)

    # -------------------------
    # Encode categorical features
    # -------------------------
    df["Sex"] = df["Sex"].map({"male": 0, "female": 1})
    df["Embarked"] = df["Embarked"].map({"S": 0, "C": 1, "Q": 2})

    # -------------------------
    # Define features + target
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

    TARGET = "Survived"

    X = df[FEATURE_COLUMNS]
    y = df[TARGET]

    # -------------------------
    # Train/test split
    # -------------------------
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # -------------------------
    # Train model
    # -------------------------
    model = xgb.XGBClassifier()
    model.fit(X_train, y_train)

    # -------------------------
    # Evaluate
    # -------------------------
    y_pred = model.predict(X_test)

    print("\nClassification Report:\n")
    print(classification_report(y_test, y_pred))

    print("\nConfusion Matrix:\n")
    print(confusion_matrix(y_test, y_pred))

    # -------------------------
    # Save model
    # -------------------------
    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, MODEL_PATH)

    print(f"\nModel saved at: {MODEL_PATH}")


if __name__ == "__main__":
    main()
