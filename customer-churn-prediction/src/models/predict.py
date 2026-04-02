import joblib

def predict(X):
    model = joblib.load('artifacts/models/churn_model.pkl')
    return model.predict_proba(X)[:,1]
