import unittest
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from file_encryptor import FileEncryptor

class TestFileEncryptor(unittest.TestCase):

    def test_file_not_found(self):
        print("\nRunning test_file_not_found...")
        result = FileEncryptor.compare("not_existing.txt")
        print(f"Result: {result}")
        self.assertEqual(result, "Error: File not found")
        print("test_file_not_found passed")

    def test_successful_read_and_encrypt(self):
        print("\nRunning test_successful_read_and_encrypt...")

        file_path = "read.txt"
        key = FileEncryptor.generate_key()
        result = FileEncryptor.compare(file_path, key)

        print("Ur dunguudiig haritsuulya:\n", result, "\n")

        self.assertIn("Anhnii file dotorh content", result)
        self.assertIn("Encrypted Content (Base64)", result)
        self.assertIn("Decrypted Content", result)
        print("test_successful_read_and_encrypt passed ")

    def test_encryption_and_decryption_works(self):

        print("\nRunning test_encryption_and_decryption_works...")
        original = "Sain baina uu! \n Ugluunii mend!"
        key = FileEncryptor.generate_key()

        encrypted = FileEncryptor.encrypt(original, key)
        decrypted = FileEncryptor.decrypt(encrypted, key)

        print(f"Anh: {original}")
        print(f"Encrypted (Base64): {encrypted}")
        print(f"Decrypted: {decrypted}")

        self.assertNotEqual(original, encrypted)
        self.assertEqual(original, decrypted)
        print("test_encryption_and_decryption_works passed")


if __name__ == "__main__":
    unittest.main()
