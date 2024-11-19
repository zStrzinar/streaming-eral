import matplotlib.pyplot as plt
import numpy as np

HALF_PAGE_WIDTH = 3.5
FULL_PAGE_WIDTH = 7
HALF_PAGE_HEIGHT = 4.5
FULL_PAGE_HEIGHT = 9

def get_colormap(number_of_colors: int) -> str:
    """ Get colormap name from number of required colors

    see: https://matplotlib.org/stable/tutorials/colors/colormaps.html

    :param number_of_colors: number of required colors
    :return: colormap string
    """

    if number_of_colors <= 8:
        colormap = 'Dark2'
    elif number_of_colors == 9:
        colormap = 'Set1'
    elif number_of_colors == 10:
        colormap = 'tab10'
    elif number_of_colors <= 12:
        colormap = 'Paired'
    elif number_of_colors <= 20:
        colormap = 'tab20'
    else:
        colormap = 'gist_ncar'

    return colormap

def get_markers(number_of_colors: int):
    markers = ['o', 'v', '^', '<', '>', 's', 'p', '*', 'h', 'H', 'D', 'd']
    return markers[:number_of_colors]

def _get_vertical_cols_rows(n: int) -> tuple[int, int]:
    if n == 4:
        return 2, 2
    if n <= 5:
        return n, 1
    if n == 6:
        return 3, 2
    if n == 8:
        return 4, 2
    if 6 < n <= 9:
        return 3,3
    if 9 < n <= 12:
        return 4, 3
    if 12 < n <= 16:
        return 4, 4
    if 16 < n <= 20:
        return 4, 5
    if 20 < n <= 25:
        return 5, 5
    else:
        return 5, np.ceil(n / 5).astype(int)


def get_cols_rows(n: int, horizontal: bool = False) -> tuple[int, int]:
    cols, rows = _get_vertical_cols_rows(n)
    return (cols, rows) if not horizontal else (rows, cols)


def get_col_row(i: int, total: int, horizontal: bool = False) -> tuple[int, int]:
    n_cols, n_rows = get_cols_rows(total, horizontal=horizontal)
    row = i // n_cols
    col = i - row * n_cols
    return col, row


def get_axis(axes: np.ndarray, i: int, horizontal: bool = False) -> plt.Axes:
    total: int = axes.size
    cols, rows = get_cols_rows(total, horizontal=horizontal)
    if horizontal:
        cols, rows = rows, cols
    col, row = get_col_row(i, total)
    if horizontal:
        col, row = row, col
    if cols == 1 or rows == 1:
        return axes[i]
    else:
        return axes[row][col]
