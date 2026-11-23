import sys

def create_list(n):
    lst = [x**2 for x in range(n)]
    return lst

def create_gen(n):
    gen = (x**2 for x in range(n))
    return gen

# Вызов функции списка и генератора
n = 1000000
lst = create_list(n)
gen = create_gen(n)

print(f"Размер списка: {sys.getsizeof(lst)} байт")
print(f"Размер генератора: {sys.getsizeof(gen)} байт")

# Сложность по памяти (Space Complexity) у списка - O(n),
# так как он хранит все квадраты чисел от 0 до N
# А у генератора - O(1), так как он не хранит все значения в памяти одновременно, а генерирует их по запросу.