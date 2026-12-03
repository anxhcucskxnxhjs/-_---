import pandas as pd

def average_time(path):
    """Средняя продолжительность операции, в минутах."""
    return pd.read_csv(path)["minutes"].mean()
