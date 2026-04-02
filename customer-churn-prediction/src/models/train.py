import joblib
from sklearn.ensemble import RandomForestClassifier

def train(X, y):
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X, y)
    joblib.dump(model, 'artifacts/models/churn_model.pkl')
    return model
