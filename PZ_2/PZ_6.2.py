#Дан целочисленный список размера N. Найти максимальное количество его одинаковых элементов.

import random

n = int(input("Введите размер списка N: "))

# Генерируем список (числа от 1 до 5, чтобы чаще были повторы)
my_list = []
i = 0
while i < n:
    my_list.append(random.randint(1, 5))
    i += 1

print("Исходный список:", my_list)

# Находим максимальное количество повторов
max_count = 0
for item in my_list:
    # Метод count() считает, сколько раз элемент встречается в списке
    current_count = my_list.count(item)
    if current_count > max_count:
        max_count = current_count

print(f"Максимальное количество одинаковых элементов: {max_count}")