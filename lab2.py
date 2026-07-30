import hashlib
class HashFunction:

    def __init__(self):
        self.max_value = (1 << 30) - 1

    def hash_with_salt(self, item, salt):
        data_with_salt = f"{item}{salt}".encode("utf-8")
        hash_byte = hashlib.sha3_256(data_with_salt).digest()
        hash_int = int.from_bytes(hash_byte)
        return hash_int & self.max_value
print(round(4.51))