import numpy as np


hours = np.arange(0, 22, 3)
line = np.linspace(0, 1, 5)
zeros = np.zeros(6, dtype=int)
unknown_table = np.full((2, 3), -1)
identity = np.eye(3)

print("Массив hours:", hours)
print("Форма (shape):", hours.shape)
print("Размерность (ndim):", hours.ndim)
print("Количество элементов (size):", hours.size)
print("Тип данных (dtype):", hours.dtype)



print("Третий элемент:", hours[2])
print("Последний элемент:", hours[-1])
print("С 2 по 5 индекс:", hours[2:6])
print("Каждый второй:", hours[::2])
print("В обратном порядке:", hours[::-1])

# Создаем матрицу температур (как в задании)
temperatures = np.array([
    [12, 14, 13, 15],
    [11, 13, 16, 17],
    [10, 12, 15, 18]
])

# Выводим характеристики
print("Форма:", temperatures.shape)
print("Число измерений:", temperatures.ndim)
print("Число элементов:", temperatures.size)


print("Элемент [1, 2]:", temperatures[1, 2])
print("Первая строка:", temperatures[0, :])
print("Последний столбец:", temperatures[:, -1])
print("Первые 2 строки без 1 стобца:\n", temperatures[:2, 1:])
center = temperatures[0:2, 1:3]
print("Центральный фрагмент:\n", center)
print("Его форма:", center.shape)


matrix = np.arange(1, 26).reshape(5, 5)
print("Исходная матрица:\n", matrix)


print("\n1. Первые 3 строки:\n", matrix[:3, :])
print("Форма:", matrix[:3, :].shape)


print("\n2. Последние 2 строки:\n", matrix[-2:, :])
print("Форма:", matrix[-2:, :].shape)


print("\n3. Первые 2 столбца:\n", matrix[:, :2])
print("Форма:", matrix[:, :2].shape)
print("\n4. Фрагмент 1-3 и 2-4:\n", matrix[1:4, 2:5])
print("Форма:", matrix[1:4, 2:5].shape)
print("\n5. Правый нижний угол:\n", matrix[-2:, -2:])
print("Форма:", matrix[-2:, -2:].shape)



changed_hours = hours.copy()

changed_hours[2:5] = 99
changed_hours[::2] = -1

print("Измененный hours:", changed_hours)
print("Исходный hours:", hours)

changed_matrix = matrix.copy()

changed_matrix[1, :] = 0
changed_matrix[:, -1] = -1
changed_matrix[1:4, 1:4] = 100

print("\nИтоговая матрица:\n", changed_matrix)
print("\nИсходная матрица (должна быть без изменений):\n", matrix)


numbers = np.arange(12)
table = numbers.reshape(3, 4)
transposed = table.T

print("Форма numbers:", numbers.shape)
print("Форма table:", table.shape)
print("Форма transposed:", transposed.shape)