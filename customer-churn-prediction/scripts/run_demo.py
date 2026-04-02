import os
import pandas as pd
from sklearn.datasets import make_classification
from src.pipelines.training_pipeline import run as train_run
from src.pipelines.inference_pipeline import run as infer_run

def synthesize_dataset(path='data/raw/churn.csv', n=50000, features=15):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    X, y = make_classification(n_samples=n, n_features=features, n_informative=10, n_redundant=2, n_classes=2, random_state=42)
    df = pd.DataFrame(X, columns=[f'feat_{i}' for i in range(features)])
    df['churn'] = y
    df.to_csv(path, index=False)
    return path

if __name__ == '__main__':
    csv_path = synthesize_dataset()
    print('Training model...')
    model = train_run(csv_path)

    import numpy as np
    X_test = np.random.random((10, 15))
    y_hat = infer_run(X_test)
    print('Sample predictions:', y_hat[:5])
