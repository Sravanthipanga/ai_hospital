import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
import joblib

# 1. Load the Heart Disease Dataset from UCI Repository
url = "https://archive.ics.uci.edu/ml/machine-learning-databases/heart-disease/processed.cleveland.data"
column_names = ['age', 'sex', 'cp', 'trestbps', 'chol', 'fbs', 'restecg', 'thalach', 'exang', 'oldpeak', 'slope', 'ca', 'thal', 'target']

print("Downloading dataset...")
df = pd.read_csv(url, names=column_names, na_values="?")

# 2. Preprocessing
# Drop rows with missing values
df = df.dropna()

# Select features  (Age, Sex, Blood Pressure, Cholesterol)
features = ['age', 'sex', 'trestbps', 'chol']
X = df[features]
y = df['target'].apply(lambda x: 1 if x > 0 else 0) # Convert 1-4 to 1 (Disease)

# 3. Train the Model
print("Training model...")
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = LogisticRegression()
model.fit(X_train, y_train)

# 4. Save the Model
joblib.dump(model, 'ml_models/heart_model.pkl')
print("Success! Model saved to 'ml_models/heart_model.pkl'")
print("Test Accuracy:", model.score(X_test, y_test))