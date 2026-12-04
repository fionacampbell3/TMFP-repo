import hashlib

with open("hashes.txt", "r") as f:
    for line in f:
        expected_hash, filename = line.strip().split("  ")

        with open(filename, "rb") as file:
            actual_hash = hashlib.sha256(file.read()).hexdigest()

        if actual_hash == expected_hash:
            print(filename, "Checksum verified!")
        else:
            print(filename, "Checksum mismatch!")
