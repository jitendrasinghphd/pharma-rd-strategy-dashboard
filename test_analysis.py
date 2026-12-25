import pytest
from analysis import *

x = pd.read_csv("data.csv")
r = pd.read_csv("results.csv")


def test_0():
    assert r.total.tolist() == [37, 55, 50]


def test_1():
    assert r.Q4.sum() == 42 and r.total.sum() == 142


def test_2():
    x.date = pd.to_datetime(x.date)
    with pytest.raises(ValueError):
        counts(pd.concat([x, x]))
