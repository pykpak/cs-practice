import numpy as np

hours = np.arange(0, 22, 3)
line = np.linspace(0, 1, 5)
zeros = np.zeros(6, dtype=int)
unknown_table = np.full((2, 3), -1)
identity = np.eye(3)

print(f"hours: {hours}")
print(f"shape: {hours.shape}, ndim: {hours.ndim}, size: {hours.size}, dtype: {hours.dtype}")


print(f"Третий элемент: {hours[2]}")
print(f"Последний элемент: {hours[-1]}")
print(f"Элементы с индексами 2-5: {hours[2:6]}")
print(f"Каждый второй элемент: {hours[::2]}")
print(f"В обратном порядке: {hours[::-1]}")


temperatures = np.array([
    [12, 14, 13, 15],
    [11, 13, 16, 17],
    [10, 12, 15, 18],
])

print(f"Форма: {temperatures.shape}, ndim: {temperatures.ndim}, size: {temperatures.size}")
print(f"Вторая строка, третий столбец: {temperatures[1, 2]}")
print(f"Первая строка: {temperatures[0]}")
print(f"Последний столбец: {temperatures[:, -1]}")
print(f"Первые две строки без первого столбца:\n{temperatures[:2, 1:]}")
print(f"Центральный фрагмент 2x2:\n{temperatures[0:2, 1:3]}")


matrix = np.arange(1, 26).reshape(5, 5)
print(f"Первые три строки:\n{matrix[:3]}")
print(f"Последние две строки:\n{matrix[-2:]}")
print(f"Первые два столбца:\n{matrix[:, :2]}")
print(f"Строки 1-3 и столбцы 2-4:\n{matrix[1:4, 2:5]}")
corner = matrix[3:, 3:]
print(f"Угловой блок 2x2:\n{corner}")
print(f"Форма углового блока: {corner.shape}")


changed_hours = hours.copy()
changed_hours[2:5] = 99
changed_hours[1::2] = -1
print(f"changed_hours: {changed_hours}")
print(f"Исходный hours: {hours}")

changed_matrix = matrix.copy()
changed_matrix[0, :] = 0
changed_matrix[:, -1] = -1
changed_matrix[1:4, 1:4] = 100

print(f"\nchanged_matrix:\n{changed_matrix}")
print(f"Исходная matrix:\n{matrix}")


numbers = np.arange(12)
table = numbers.reshape(3, 4)
transposed = table.T

print(f"Форма numbers: {numbers.shape}")
print(f"Форма table: {table.shape}")
print(f"Форма transposed: {transposed.shape}")
