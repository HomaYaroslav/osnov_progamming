def hash(string: str) -> int:
    hash_value = 0
    for char in string:
        hash_value += ord(char)
    return hash_value %10

print(hash("lorem"))
print(hash("ipsum"))
print(hash("sit"))