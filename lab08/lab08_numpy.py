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
print('В обратном порядке: ', hours[::-1])