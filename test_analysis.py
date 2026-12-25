from analysis import *


def test_enumeration():
    d = simulate()
    o = enumerate_options(d)
    assert o.projects.nunique() == 256
    assert select(o, 0, 0).projects == "Hold"
    assert select(o, 15, 9, 1).projects == "Hold"


def test_constraints():
    o = enumerate_options(simulate())
    for n in range(5, 12):
        vals = [select(o, b, n) for b in range(6, 22)]
        assert all(x.staff <= n and x.cost <= i + 6 for i, x in enumerate(vals))
        assert np.all(np.diff([x.score for x in vals]) >= 0)


def test_small_example():
    o = enumerate_options(simulate().iloc[:2])
    assert select(o, 4, 3).projects == "Atlas"
    assert select(o, 2, 2).projects == "Birch"
