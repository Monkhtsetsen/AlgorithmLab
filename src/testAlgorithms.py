import unittest
from src.algorithms import (
insertion_sort,
merge_sort,
quick_sort,
recursive_binary_search,
iterative_binary_search,
max_divide_conquer
)
from typing import List

class TestAlgorithms(unittest.TestCase):

    def read_test_cases(self, filename="numbers.txt") -> List[List[int]]:
        test_cases = []
        with open(filename, "r") as f:
            for line in f:
                if line.strip():
                    arr = list(map(int, line.strip().split()))
                    test_cases.append(arr)
        return test_cases

    def test_sorting_algorithms(self):
        test_arrays = self.read_test_cases()
        for i, arr in enumerate(test_arrays, start=1):
            original = arr.copy()
            expected = sorted(arr)

            insertion_sorted = insertion_sort(arr)
            merge_sorted = merge_sort(arr)
            quick_sorted = quick_sort(arr)

            print(f"\n=== Sorting Test Case {i} ===")
            print(f"Original array        : {original}")
            print(f"Insertion Sort result : {insertion_sorted}")
            print(f"Merge Sort result     : {merge_sorted}")
            print(f"Quick Sort result     : {quick_sorted}")

            self.assertEqual(insertion_sorted, expected, f"Insertion Sort failed on case {i}")
            self.assertEqual(merge_sorted, expected, f"Merge Sort failed on case {i}")
            self.assertEqual(quick_sorted, expected, f"Quick Sort failed on case {i}")

    def test_binary_search(self):
        test_arrays = self.read_test_cases()
        for i, arr in enumerate(test_arrays, start=1):
            sorted_arr = sorted(arr)
            target = sorted_arr[0]  # pick first element

            rec_index = recursive_binary_search(sorted_arr, target)
            iter_index = iterative_binary_search(sorted_arr, target)

            print(f"\n=== Binary Search Test Case {i} ===")
            print(f"Sorted array    : {sorted_arr}")
            print(f"Search target   : {target}")
            print(f"Recursive result: index {rec_index}, value {sorted_arr[rec_index] if rec_index != -1 else 'Not Found'}")
            print(f"Iterative result: index {iter_index}, value {sorted_arr[iter_index] if iter_index != -1 else 'Not Found'}")

            self.assertNotEqual(rec_index, -1, f"Recursive Binary Search failed on case {i}")
            self.assertNotEqual(iter_index, -1, f"Iterative Binary Search failed on case {i}")
            self.assertEqual(sorted_arr[rec_index], target)
            self.assertEqual(sorted_arr[iter_index], target)

    def test_max_divide_conquer(self):
        test_arrays = self.read_test_cases()
        for i, arr in enumerate(test_arrays, start=1):
            expected = max(arr)
            result = max_divide_conquer(arr)

            print(f"\n=== Max Value Test Case {i} ===")
            print(f"Array    : {arr}")
            print(f"Max value: {result} (expected {expected})")

            self.assertEqual(result, expected, f"Max Divide & Conquer failed on case {i}")


if __name__ == "__main__":
    unittest.main()
