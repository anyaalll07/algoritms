import random
import time
import bisect

def binary_search(arr, target):
    
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1

# создаём отсортированный список
arr = sorted(random.sample(range(100000), 10000))
target = arr[len(arr)//2]  

# проверяем бинарный поиск
print("Поиск элемента:", target)
index = binary_search(arr, target)
print("Индекс найденного элемента:", index)

# сравниваем с методом bisect
t0 = time.perf_counter()
for _ in range(1000):
    binary_search(arr, target)
t1 = time.perf_counter()

t2 = time.perf_counter()
for _ in range(1000):
    i = bisect.bisect_left(arr, target)
t3 = time.perf_counter()

print(f"Время бинарного поиска: {t1 - t0:.6f} сек")
print(f"Время bisect: {t3 - t2:.6f} сек")