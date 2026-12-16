import numpy as np

def make_table(rows, columns):
    return np.arange(rows * columns).reshape(rows, columns).tolist()

def rectangle(matrix, row_start, row_stop, column_start, column_stop):
    return np.asarray(matrix)[row_start:row_stop, column_start:column_stop].tolist()

def replace_rectangle(matrix, row_start, row_stop, column_start, column_stop, value):
    arr = np.array(matrix).copy()
    arr[row_start:row_stop, column_start:column_stop] = value
    return arr.tolist()

def matrix_vector_product(matrix, vector):
    return (np.asarray(matrix) @ np.asarray(vector)).tolist()

def matrix_multiply(left, right):
    return (np.asarray(left) @ np.asarray(right)).tolist()

def transpose_matrix(matrix):
    return np.asarray(matrix).T.tolist()

def solve_system(matrix, vector):
    arr = np.asarray(matrix)
    vec = np.asarray(vector)
    x = np.round(np.linalg.solve(arr, vec), 6)
    return x.tolist()

def tensor_channel_mean(tensor):
    arr = np.asarray(tensor)
    return arr.mean(axis=-1).tolist()

def point_distance(first, second):
    first = np.asarray(first)
    second = np.asarray(second)
    return round(np.linalg.norm(first - second), 6)