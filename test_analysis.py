from src.analyze import average_time

def test_average():
    assert average_time("data/raw/sample.csv") == 16
