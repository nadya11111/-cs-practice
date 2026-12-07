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


def matrix_multiply(left: list[list[float]], right: list[list[float]]) -> list[list[float]]:
    arr_left = np.array(left)
    arr_right = np.array(right)

    result = arr_left @ arr_right

    return result.tolist()


def transpose_matrix(matrix: list[list[float]]) -> list[list[float]]:
    arr = np.array(matrix)
    transposed = arr.T

    return transposed.tolist()


def solve_system(matrix: list[list[float]], vector: list[float]) -> list[float]:
    arr_m = np.array(matrix)
    arr_v = np.array(vector)
    solution = np.linalg.solve(arr_m, arr_v)

    rounded_solution = np.round(solution, 6)

    return rounded_solution.tolist()


def tensor_channel_mean(tensor: list) -> list:
    arr = np.array(tensor)
    mean_tensor = arr.mean(axis=-1)

    return mean_tensor.tolist()


def point_distance(first: list[float], second: list[float]) -> float:
    arr_first = np.array(first)
    arr_second = np.array(second)
    distance = np.linalg.norm(arr_first - arr_second)

    return round(float(distance), 6)