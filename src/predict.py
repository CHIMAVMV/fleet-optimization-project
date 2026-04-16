import joblib
import pandas as pd

model = joblib.load("../model.pkl")

# Example input
input_data = pd.DataFrame({
    'hour': [8],
    'day': [15],
    'weekday': [2]
})

prediction = model.predict(input_data)

print("Predicted Demand:", prediction)