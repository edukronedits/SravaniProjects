def validate(df):
    missing = df.isnull().sum().sum()
    return missing == 0
