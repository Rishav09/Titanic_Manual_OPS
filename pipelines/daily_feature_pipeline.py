import pandas as pd

from config import PROCESSED_DATA_PATH, DAILY_DATA_PATH
from data_gen import generate_random_passenger
from features import preprocess


def main() -> None:
    historical_df = pd.read_csv(PROCESSED_DATA_PATH)
    next_passenger_id = int(historical_df["PassengerId"].max()) + 1

    daily_df = generate_random_passenger(next_passenger_id)
    daily_df = preprocess(daily_df)

    DAILY_DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
    daily_df.to_csv(DAILY_DATA_PATH, index=False)

    print(f"Daily features saved to: {DAILY_DATA_PATH}")
    print(daily_df.head())


if __name__ == "__main__":
    main()