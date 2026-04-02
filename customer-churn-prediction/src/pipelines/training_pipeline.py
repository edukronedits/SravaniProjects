from src.data.ingestion import read_csv
from src.data.validation import validate
from src.data.transformation import transform
from src.features.feature_engineering import create_features
from src.models.train import train

def run(path):
    df = read_csv(path)
    assert validate(df)
    df = transform(df)
    df = create_features(df)
    model = train(df.drop(columns=['churn']), df['churn'])
    return model
