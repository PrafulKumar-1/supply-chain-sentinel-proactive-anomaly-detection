import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix
from datetime import datetime, timedelta

# Generate synthetic supply chain data
def generate_synthetic_data(n_samples=100):
    np.random.seed(42)
    data = {
        'Date': [datetime(2023, 1, 1) + timedelta(days=i) for i in range(n_samples)],
        'OrderQuantity': np.random.randint(10, 100, n_samples),
        'ShippingTime': np.random.randint(1, 10, n_samples),
        'SupplierReliability': np.random.rand(n_samples),
        'ExternalFactor': np.random.rand(n_samples), #e.g., weather, economic indicators
        'Disruption': np.random.choice([0, 1], n_samples, p=[0.9, 0.1]) # 0: No disruption, 1: Disruption
    }
    return pd.DataFrame(data)

# Feature Engineering (example)
def feature_engineering(df):
    df['DayOfWeek'] = df['Date'].dt.dayofweek
    df['Month'] = df['Date'].dt.month
    df = df.drop('Date', axis=1)
    return df

# Model Training
def train_model(df):
    X = df.drop('Disruption', axis=1)
    y = df['Disruption']
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    model = RandomForestClassifier(random_state=42)
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)
    print("Classification Report:\n", classification_report(y_test, y_pred))
    print("Confusion Matrix:\n", confusion_matrix(y_test, y_pred))

    return model

# Main function
def main():
    data = generate_synthetic_data()
    data = feature_engineering(data)
    model = train_model(data)

if __name__ == "__main__":
    main()