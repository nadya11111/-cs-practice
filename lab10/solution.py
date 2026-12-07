import numpy as np


def make_table(rows: int, columns: int) -> list[list[int]]:
    matrix = np.arange(rows * columns).reshape(rows, columns)
    return matrix.tolist()


def rectangle(matrix: list[list[float]], row_start: int, row_stop: int, column_start: int, column_stop: int) -> list[
    list[float]]:
    arr = np.array(matrix)
    sliced = arr[row_start:row_stop, column_start:column_stop]

    return sliced.tolist()


def replace_rectangle(matrix: list[list[float]], row_start: int, row_stop: int, column_start: int, column_stop: int,
                      value: float) -> list[list[float]]:
    arr = np.array(matrix).copy()

    arr[row_start:row_stop, column_start:column_stop] = value
    return arr.tolist()


def matrix_vector_product(matrix: list[list[float]], vector: list[float]) -> list[float]:
    arr_m = np.array(matrix)
    arr_v = np.array(vector)

    result = arr_m @ arr_v

    return result.tolist()


def transpose_matrix(matrix: list[list[float]]) -> list[list[float]]:
    arr = np.array(matrix)
    transposed = arr.T

    return transposed.tolist()


