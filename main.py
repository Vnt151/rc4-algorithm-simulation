from src.rc4 import RC4

def main():
    # Input theo đề bài
    S_INITIAL = list(range(10))
    K_SEED = [2, 4, 1, 7]
    MESSAGE = "cybersecurity"

    # Khởi tạo thuật toán
    rc4 = RC4(key=K_SEED, n=10)
    
    # Thực hiện mã hóa
    cipher_ints, stream = rc4.crypt(MESSAGE)

    print("--- RC4 Simulation (N=10) ---")
    print(f"Message:   {MESSAGE}")
    print(f"Keystream: {stream}")
    print(f"Cipher (Hex): {' '.join([hex(c) for c in cipher_ints])}")

if __name__ == "__main__":
    main()