import hashlib

# Read synthetic passwords
with open("weak_passwords.txt", "r", encoding="utf-8") as file:
    passwords = [line.rstrip("\r\n") for line in file]

# Generate MD5 hashes
with open("weak_hashes.txt", "w", encoding="utf-8") as output:
    for password in passwords:
        password_hash = hashlib.md5(
            password.encode("utf-8")
        ).hexdigest()

        output.write(password_hash + "\n")

print(f"Successfully hashed {len(passwords)} passwords.")
print("Output saved to weak_hashes.txt")