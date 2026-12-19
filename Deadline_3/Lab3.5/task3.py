import time
import random

def find_duplicates(arr):
    duplicates = []
    for i in range(len(arr)):
        for j in range(i+1, len(arr)):
            if arr[i] == arr[j]:
                duplicates.append(arr[i])
    return duplicates

arr = [random.randint(1, 10000) for _ in range(5000)]

start_time = time.time()
duplicates = find_duplicates(arr)
end_time = time.time()

print(f"Время выполнения функции для списка длиной 5000: {end_time - start_time} секунд")

arr = [random.randint(1, 10000) for _ in range(10000)]

start_time = time.time()
duplicates = find_duplicates(arr)
end_time = time.time()

print(f"Время выполнения функции для списка длиной 10000: {end_time - start_time} секунд, примерно в 4 раза больше, чем для списка длиной 5000")


