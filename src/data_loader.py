import pandas as pd

def load_cases(filepath):
    df = pd.read_csv(filepath)
    return df