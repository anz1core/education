import time
import random

# Медленное решение
def find_pair_slow(arr, target):
    for i in range(len(arr)):
        for j in range(i + 1, len(arr)):
            if arr[i] + arr[j] == target:
                return (arr[i], arr[j])
    return None

# Ваше быстрое решение O(n)
def find_pair_fast(arr, target):
    seen = set()
    for num in arr:
        complement = target - num
        if complement in seen:
            return (complement, num)
        seen.add(num)
    return None

random_list = [random.randint(1, 100000) for _ in range(10000)]
target = random.randint(2, 200000)

start_time = time.time()
result_slow = find_pair_slow(random_list, target)
end_time = time.time()
print(f"Медленная функция: {end_time - start_time} секунд")

start_time = time.time()
result_fast = find_pair_fast(random_list, target)
end_time = time.time()
print(f"Быстрая функция: {end_time - start_time} секунд")