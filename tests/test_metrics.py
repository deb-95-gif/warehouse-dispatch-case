import pandas as pd

def test_gap_calc():
    target=45; avg=150
    assert (avg-target)==105
