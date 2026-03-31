import pandas as pd


def preprocess(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    df.columns = [col.strip() for col in df.columns]

    selected_cols = [
        "PassengerId",
        "Sex",
        "Age",
        "Pclass",
        "Fare",
        "Parch",
        "SibSp",
        "Embarked",
        "Survived",
    ]
    df = df[selected_cols]

    fill_values = {
        "Age": df["Age"].mean(),
        "Embarked": df["Embarked"].mode()[0],
    }
    df = df.fillna(fill_values)

    df["family_size"] = df["SibSp"] + df["Parch"] + 1
    df["is_alone"] = (df["family_size"] == 1).astype(int)
    df["event_time"] = pd.Timestamp.now()

    return df