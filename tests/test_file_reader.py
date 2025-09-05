import unittest
from src.file_reader import read_file
class TestFileReader(unittest.TestCase):
    def test_file_not_found(self):
        print("file_not_found running ")
        result = read_file("not_existing.txt")
        self.assertEqual(result, "Error: File not found")
        print("file_not_found passed \n")
    def test_file_success(self):
        print("Running file_success ")
        result = read_file("resources/text.txt")
        normalized = "".join(c for c in result if c.isalpha() or c.isspace()).lower()
        self.assertIn("paragraph", normalized)
        print(normalized)
        print("file_success passed \n")

if __name__ == "__main__":
    print("python unittest ehelj baina")
    unittest.main()
    print("testuud duussan")

    # python -m unittest tests/file_reader.py