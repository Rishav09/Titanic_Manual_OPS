import pandas as pd
from pathlib import Path

from config import RAW_DATA_PATH, PROCESSED_DATA_PATH
from features import preprocess


def main() -> None:
    df = pd.read_csv(RAW_DATA_PATH)
    df = preprocess(df)

    PROCESSED_DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(PROCESSED_DATA_PATH, index=False)

    print(f"Backfill completed. Saved to: {PROCESSED_DATA_PATH}")
    print(df.head())


if __name__ == "__main__":
    main()