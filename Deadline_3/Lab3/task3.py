def binary_search(arr, target, low=None, high=None):
    if low is None and high is None:
        low, high = 0, len(arr) - 1

    if low > high:
        return -1

    mid = (low + high) // 2

    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return binary_search(arr, target, mid + 1, high)
    else:
        return binary_search(arr, target, low, mid - 1)

my_list = [10, 20, 30, 40, 50, 60, 70]
print(binary_search(my_list, 40)) 
print(binary_search(my_list, 99)) 