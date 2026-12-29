import numpy as np

from matplotlib.figure import Figure


def test_weighted_wiggle_integer_input():
    y = np.array([[1, 3, 2, 4, 2], [2, 1, 3, 2, 3], [1, 2, 1, 3, 1]])
    a, b = Figure().subplots(2)
    integer = a.stackplot(np.arange(5), y, baseline="weighted_wiggle")
    floating = b.stackplot(np.arange(5), y.astype(float), baseline="weighted_wiggle")
    for first, second in zip(integer, floating):
        np.testing.assert_allclose(
            first.get_paths()[0].vertices, second.get_paths()[0].vertices
        )
