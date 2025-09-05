import unittest
from src.algorithms import insertion_sort, merge_sort, recursive_binary_search, max_divide_conquer

class TestAlgorithms(unittest.TestCase):

    def setUp(self):
        self.arr = [5, 2, 9, 1, 5, 6]

    def test_insertion_sort(self):
        print("\n Running insertion_sort test ")
        print(f"Input: {self.arr}")
        sorted_arr = insertion_sort(self.arr)
        print(f"Output: {sorted_arr}")
        self.assertEqual(sorted_arr, sorted(self.arr))
        print("insertion_sort passed")

    def test_merge_sort(self):
        print("\n Running merge_sort test ")
        print(f"Input: {self.arr}")
        sorted_arr = merge_sort(self.arr)
        print(f"Output: {sorted_arr}")
        self.assertEqual(sorted_arr, sorted(self.arr))
        print("merge_sort passed ")

    def test_recursive_binary_search(self):
        print("\nRunning recursive_binary_search test")
        sorted_arr = sorted(self.arr)
        target = 5
        print(f"Input: {sorted_arr}, target: {target}")
        index = recursive_binary_search(sorted_arr, target)
        print(f"Found index: {index}, value at index: {sorted_arr[index]}")
        self.assertEqual(sorted_arr[index], target)
        print("recursive_binary_search passed")

    def test_max_divide_conquer(self):
        print("\n Running max_divide_conquer test")
        print(f"Input: {self.arr}")
        max_val = max_divide_conquer(self.arr)
        print(f"Max value: {max_val}")
        self.assertEqual(max_val, max(self.arr))
        print("max_divide_conquer passed")

if __name__ == "__main__":
    print(" Starting tests ")
    unittest.main(verbosity=2)
    print("\n All tests finished ")
