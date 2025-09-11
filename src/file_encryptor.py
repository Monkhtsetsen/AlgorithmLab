import os
import base64
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import padding
from cryptography.hazmat.backends import default_backend

class FileEncryptor:

    @staticmethod
    def generate_key() -> bytes:
        return os.urandom(16)

    @staticmethod
    def encrypt(plain_text: str, key: bytes) -> str:
        padder = padding.PKCS7(128).padder()
        padded_data = padder.update(plain_text.encode()) + padder.finalize()

        iv = os.urandom(16)
        cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=default_backend())
        encryptor = cipher.encryptor()
        encrypted = encryptor.update(padded_data) + encryptor.finalize()

        return base64.b64encode(iv + encrypted).decode()

    @staticmethod
    def decrypt(encrypted_text: str, key: bytes) -> str:
        data = base64.b64decode(encrypted_text.encode())
        iv = data[:16]
        encrypted_data = data[16:]

        cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=default_backend())
        decryptor = cipher.decryptor()
        decrypted_padded = decryptor.update(encrypted_data) + decryptor.finalize()

        unpadder = padding.PKCS7(128).unpadder()
        decrypted = unpadder.update(decrypted_padded) + unpadder.finalize()
        return decrypted.decode()

    @staticmethod
    def compare(file_path: str, key: bytes = None) -> str:
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                content = f.read()

            if key is None:
                key = FileEncryptor.generate_key()

            encrypted = FileEncryptor.encrypt(content, key)
            decrypted = FileEncryptor.decrypt(encrypted, key)

            return (
                "Anhnii file dotorh content\n"
                f"{content}\n"
                "Encrypted Content (Base64)\n"
                f"{encrypted}\n"
                "Decrypted Content\n"
                f"{decrypted}"
            )

        except FileNotFoundError:
            return "Error: File not found"
        except Exception as e:
            return f"Error: {e}"


if __name__ == "__main__":
    # Ask user for file path like Java main()
    file_path = input("Unshuulah file iin zamiig ugnu uu: ").strip()

    # Remove quotes if user pasted path with quotes
    if file_path.startswith('"') and file_path.endswith('"'):
        file_path = file_path[1:-1]

    result = FileEncryptor.compare(file_path)
    print(result)
