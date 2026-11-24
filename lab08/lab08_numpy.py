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