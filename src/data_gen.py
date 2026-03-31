import random
import pandas as pd


def generate_random_passenger(passenger_id: int) -> pd.DataFrame:
    pick_random = random.uniform(0, 2)
    survived = pick_random >= 1

    if survived:
        unif = random.uniform(0, 1)

        sex = "male" if unif < 109 / 342 else "female"

        if unif < 136 / 342:
            pclass = 1
        elif unif < 223 / 342:
            pclass = 2
        else:
            pclass = 3

        age = random.uniform(0.42, 80.0)

        if unif < 0.25:
            fare = random.uniform(0.0, 12.47)
        elif unif < 0.50:
            fare = random.uniform(12.47, 26.0)
        elif unif < 0.75:
            fare = random.uniform(26.0, 57.0)
        else:
            fare = random.uniform(57.0, 512.0)

        if unif < 233 / 342:
            parch = 0
        elif unif < (233 + 65) / 342:
            parch = 1
        elif unif < (233 + 65 + 40) / 342:
            parch = 2
        else:
            parch = round(random.uniform(3.0, 5.0))

        if unif < 210 / 342:
            sibsp = 0
        elif unif < (210 + 112) / 342:
            sibsp = 1
        else:
            sibsp = round(random.uniform(2.0, 4.0))

        if unif < 219 / 342:
            embarked = "S"
        elif unif < (219 + 93) / 342:
            embarked = "C"
        else:
            embarked = "Q"

    else:
        unif = random.uniform(0, 1)

        sex = "male" if unif < 468 / 549 else "female"

        if unif < 80 / 549:
            pclass = 1
        elif unif < 177 / 549:
            pclass = 2
        else:
            pclass = 3

        age = random.uniform(1.0, 74.0)

        if unif < 0.25:
            fare = random.uniform(0.0, 7.85)
        elif unif < 0.50:
            fare = random.uniform(7.85, 10.5)
        elif unif < 0.75:
            fare = random.uniform(10.5, 26.0)
        else:
            fare = random.uniform(26.0, 263.0)

        if unif < 445 / 549:
            parch = 0
        elif unif < (445 + 53) / 549:
            parch = 1
        elif unif < (445 + 53 + 40) / 549:
            parch = 2
        else:
            parch = round(random.uniform(3.0, 6.0))

        if unif < 398 / 549:
            sibsp = 0
        elif unif < (398 + 97) / 549:
            sibsp = 1
        else:
            sibsp = round(random.uniform(2.0, 6.0))

        if unif < 427 / 549:
            embarked = "S"
        elif unif < (427 + 75) / 549:
            embarked = "C"
        else:
            embarked = "Q"

    df = pd.DataFrame({
        "PassengerId": [passenger_id],
        "Sex": [sex],
        "Age": [age],
        "Pclass": [pclass],
        "Fare": [fare],
        "Parch": [parch],
        "SibSp": [sibsp],
        "Embarked": [embarked],
        "Survived": [int(survived)],
    })

    return df