from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
import pandas as pd
import joblib

from data_preprocessing import load_and_clean_data
from feature_engineering import create_features

df = load_and_clean_data("C:/Users/Deborah Ajiboye/Documents/fleet-optimization-project/data/raw/uber.csv")
data = create_features(df)

X = data[['hour', 'day', 'weekday']]
y = data['demand']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

model = RandomForestRegressor()
model.fit(X_train, y_train)

print("Model Score:", model.score(X_test, y_test))

joblib.dump(model, "../model.pkl")