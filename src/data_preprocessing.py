import pandas as pd

def load_and_clean_data(path):
    df = pd.read_csv(path)

    df['pickup_datetime'] = pd.to_datetime(df['pickup_datetime'])

    df['hour'] = df['pickup_datetime'].dt.hour
    df['day'] = df['pickup_datetime'].dt.day
    df['weekday'] = df['pickup_datetime'].dt.weekday

    # Drop missing values
    df = df.dropna()

    return df