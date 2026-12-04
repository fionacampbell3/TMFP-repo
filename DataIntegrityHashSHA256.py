import hashlib

files = [
    "CTA_RailLines.csv",
    "CTA_train.csv",
    "Grocery_Stores.csv",
    "chicago_health.csv",
    "neighborhood_boundaries.csv"
]

with open("hashes.txt", "w") as output:
    for filename in files:
        with open(filename, "rb") as f:
            file_hash = hashlib.sha256(f.read()).hexdigest()

        output.write(f"{file_hash}  {filename}\n")
        print(filename, file_hash)
