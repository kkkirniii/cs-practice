import numpy as np

hours = np.arange(0, 22, 3)
line = np.linspace(0, 1, 5)
zeros = np.zeros(6, dtype=int)
unknown_table = np.full((2,3), -1)
identity = np.eye(3)

print(hours)
print(line)
print(zeros)
print(unknown_table)
print(identity)

print('Третий элемент: ', hours[2])
print('Последний элемент: ', hours[-1])
print('Элементы с индексами 2-5: ', hours[2:6])
print('Каждый второй элемент: ', hours[::2])
print('В обратном порядке: ', hours[::-1], '\n')

temperatures = np.array([
    [12, 14, 13, 15],
    [11, 13, 16, 17],
    [10, 12, 15, 18],
])

print('Форма: ', temperatures.shape)
print('Число измерений: ',temperatures.ndim)
print('Число элементов: ',temperatures.size)
print(temperatures[1,2])
print(temperatures[0])
print(temperatures[:,-1])
print(temperatures[:2, 1:])
center = temperatures[0:2, 1:3]
print(center)

matrix = np.arange(1,26).reshape(5,5)
print(matrix)
print(matrix[:3, :], np.shape(matrix[:3, :]))
print(matrix[-2:, :], np.shape(matrix[-2:, :]))
print(matrix[:, :2], np.shape(matrix[:, :2]))
print(matrix[1:4, 2:5], np.shape(matrix[1:4, 2:5]))
print(matrix[-2:, -2:], np.shape(matrix[-2:, -2:]))

vector = np.array([10, 20, 30, 40, 50])
vector[1:4] = 0

small_matrix = np.arange(1, 10).reshape(3, 3)
small_matrix[0, :] = -1
small_matrix[1:, 1:] = 9

#.copy() нужна потому что матрицы в нампай - изменяемый объект,
# и если мы сошлёмся на него через две переменные,
# то при изменении в любой из них будет меняться одна и та же матрица.
# Чтобы не менять матрицу, нужно делать copy()
changed_hours = hours.copy()

changed_hours[2:5] = 99
changed_hours[::2] = -1

print(changed_hours)
print(hours)

changed_matrix = matrix.copy()

changed_matrix[1, :] = 0
changed_matrix[:, -1] = -1
changed_matrix[1:4, 1:4] = 100

print(changed_matrix)
print(matrix)

numbers = np.arange(12)
#reshape(5,3) вызовет ошибку потому что не хватит элементов
table = numbers.reshape(3, 4)
transposed = table.T

print(numbers)
print(numbers.shape)

print(table)
print(table.shape)

print(transposed)
print(transposed.shape)