import pandas as pd

def load_metrics(file):
    return pd.read_csv(file, sep="\t")