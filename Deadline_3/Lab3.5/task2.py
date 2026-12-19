import time

lst = list(range(100_000))

start_time = time.time()
for _ in range(1000):
    lst.pop(0)
end_time = time.time()

print(f"Время удаления элемента из начала списка: {end_time - start_time} секунд")

lst = list(range(100_000))

start_time = time.time()
for _ in range(1000):
    lst.pop()
end_time = time.time()

print(f"Время удаления элемента из конца списка: {end_time - start_time} секунд")

# Вывод: операция pop() быстрее, чем pop(0), 
# потому что удаление из конца списка имеет сложность O(1), 
# в то время как удаление из начала списка имеет сложность O(n).