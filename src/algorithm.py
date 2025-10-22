from typing import List
def insertion_sort(arr: List[int]) -> List[int]:
    result = arr.copy()
    for i in range(1, len(result)):
        key = result[i]
        j = i - 1
        while j >= 0 and result[j] > key:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = key
    return result

def merge_sort(arr: List[int]) -> List[int]:
    if len(arr) <= 1:
        return arr.copy()
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)


def merge(left: List[int], right: List[int]) -> List[int]:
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


def quick_sort(arr: List[int]) -> List[int]:
    result = arr.copy()
    def _quick_sort_helper(a, low, high):
        if low < high:
            pivot_index = partition(a, low, high)
            _quick_sort_helper(a, low, pivot_index - 1)
            _quick_sort_helper(a, pivot_index + 1, high)
    def partition(a, low, high):
        pivot = a[high]
        i = low - 1
        for j in range(low, high):
            if a[j] <= pivot:
                i += 1
                a[i], a[j] = a[j], a[i]
        a[i + 1], a[high] = a[high], a[i + 1]
        return i + 1
    _quick_sort_helper(result, 0, len(result) - 1)
    return result

def recursive_binary_search(arr: List[int], target: int) -> int:
    def helper(arr, target, low, high):
        if low > high:
            return -1
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] > target:
            return helper(arr, target, low, mid - 1)
        else:
            return helper(arr, target, mid + 1, high)
    return helper(arr, target, 0, len(arr) - 1)


def iterative_binary_search(arr: List[int], target: int) -> int:
    low, high = 0, len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] > target:
            high = mid - 1
        else:
            low = mid + 1
    return -1

def max_divide_conquer(arr: List[int]) -> int:
    if len(arr) == 1:
        return arr[0]
    mid = len(arr) // 2
    left_max = max_divide_conquer(arr[:mid])
    right_max = max_divide_conquer(arr[mid:])
    return max(left_max, right_max)

def main():
    arr = list(map(int, input("Тоонуудыг зайгаар тусгаарлан оруулна уу: ").split()))
    sorted_arr = arr.copy()

    while True:
        print("\nСонголтууд:")
        print("1. Insertion Sort")
        print("2. Merge Sort")
        print("3. Quick Sort")
        print("4. Recursive Binary Search")
        print("5. Iterative Binary Search")
        print("6. Max Divide & Conquer (Find Max)")
        print("7. Exit")
        choice = input("Сонголтоо оруулна уу: ")

        if choice == "1":
            sorted_arr = insertion_sort(arr)
            print("Сортлосон массив (Insertion Sort):", sorted_arr)
        elif choice == "2":
            sorted_arr = merge_sort(arr)
            print("Сортлосон массив (Merge Sort):", sorted_arr)
        elif choice == "3":
            sorted_arr = quick_sort(arr)
            print("Сортлосон массив (Quick Sort):", sorted_arr)
        elif choice == "4":
            sorted_arr = sorted(arr)
            print("Sorted Array:", sorted_arr)
            target = int(input("Хайх тоогоо оруулна уу: "))
            index = recursive_binary_search(sorted_arr, target)
            if index != -1:
                print(f"{target} олдлоо, индекс = {index}")
            else:
                print(f"{target} олдсонгүй.")
        elif choice == "5":
            sorted_arr = sorted(arr)
            print("Sorted Array:", sorted_arr)
            target = int(input("Хайх тоогоо оруулна уу: "))
            index = iterative_binary_search(sorted_arr, target)
            if index != -1:
                print(f"{target} олдлоо, индекс = {index}")
            else:
                print(f"{target} олдсонгүй.")
        elif choice == "6":
            max_val = max_divide_conquer(arr)
            print("Массивын хамгийн их тоо:", max_val)
        elif choice == "7":
            print("Программаас гарлаа! Баярлалаа.")
            break
        else:
            print("Буруу сонголт байна. Дахин оролдоно уу!")

if __name__ == "__main__":
    main()
