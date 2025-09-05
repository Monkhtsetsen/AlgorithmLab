def insertion_sort(arr):
    a = arr.copy()
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j+1] = a[j]
            j -= 1
        a[j+1] = key
    return a

def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr)//2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)

def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

def recursive_binary_search(arr, target):
    def helper(a, t, low, high):
        if low > high:
            return -1
        mid = (low+high)//2
        if a[mid] == t:
            return mid
        elif a[mid] < t:
            return helper(a, t, mid+1, high)
        else:
            return helper(a, t, low, mid-1)
    return helper(arr, target, 0, len(arr)-1)

def max_divide_conquer(arr):
    if len(arr) == 1:
        return arr[0]
    mid = len(arr)//2
    left_max = max_divide_conquer(arr[:mid])
    right_max = max_divide_conquer(arr[mid:])
    return left_max if left_max > right_max else right_max
