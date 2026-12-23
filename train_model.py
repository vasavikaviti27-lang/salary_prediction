import os
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
import joblib

print("Generating synthetic data for Salary Prediction...")

# Set random seed for reproducibility
np.random.seed(42)

# Generate 5000 sample records
num_samples = 5000

# Age between 21 and 65
ages = np.random.randint(21, 66, size=num_samples)

# Experience depends on age (can't have 20 years exp at age 25)
experiences = []
for age in ages:
    max_exp = max(0, age - 21)
    # Random experience from 0 to max_exp
    exp = np.random.uniform(0, max_exp)
    experiences.append(round(exp, 1))

experiences = np.array(experiences)

# Base salary for a 21 year old with 0 experience
base_salary = 300000

# Salary calculation:
# Base + 15000 for each year of age over 21 + 50000 for each year of experience + noise
noise = np.random.normal(0, 50000, size=num_samples)
salaries = base_salary + ((ages - 21) * 15000) + (experiences * 50000) + noise

# Ensure no salaries drop below a realistic minimum
salaries = np.maximum(salaries, 250000)
# Round to nearest integer
salaries = np.round(salaries)

# Create DataFrame
df = pd.DataFrame({
    'Age': ages,
    'Experience': experiences,
    'Salary': salaries
})

X = df[['Age', 'Experience']]
y = df['Salary']

print("Training RandomForestRegressor model...")
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X, y)

# Evaluate locally just to be sure
sample_pred = model.predict(pd.DataFrame({'Age': [30], 'Experience': [5]}))[0]
print(f"Sample prediction for Age=30, Exp=5: INR {sample_pred:,.2f}")

# Save the model
model_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'userapp', 'ml_model')
os.makedirs(model_dir, exist_ok=True)

model_path = os.path.join(model_dir, 'salary_model.pkl')
joblib.dump(model, model_path)

print(f"Model successfully saved to {model_path}")
