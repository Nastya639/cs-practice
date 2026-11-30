import numpy as np
def make_table(rows, columns):
    return np.arange(rows * columns).reshape(rows, columns).tolist()
def rectangle(matrix, row_start, row_stop, column_start, column_stop):
    a=np.array(matrix)
    return a[row_start:row_stop, column_start:column_stop].tolist()