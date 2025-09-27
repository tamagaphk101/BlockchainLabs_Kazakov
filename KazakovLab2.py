import hashlib
import sys

def find_nonce(iin, leading_zeros=2):
    prefix = "0" * leading_zeros
    n = 0
    while True:
        s = f"{iin}{n}"
        h = hashlib.sha256(s.encode("utf-8")).hexdigest()
        if h.startswith(prefix):
            return n, s, h
        n += 1

def main():
    try:
        iin = input().strip()
        if not iin.isdigit() or len(iin) != 12:
            print("Ошибка: введите корректный ИИН из 12 цифр")
            return
        n, s, h = find_nonce(iin, leading_zeros=2)
        print(s)
        print(h)
        print(n)
    except Exception as e:
        print(f"Неожиданная ошибка: {e}")

if __name__ == "__main__":
    main()
