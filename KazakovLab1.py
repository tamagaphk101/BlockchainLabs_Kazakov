def control_digit(iin):
    s = str(iin).strip()
    if not s.isdigit():
        raise ValueError("ИИН должен содержать только цифры")
    if len(s) == 12:
        base = s[:11]
    elif len(s) == 11:
        base = s
    else:
        raise ValueError("ИИН должен быть длиной 11 или 12 символов")
    a = [int(d) for d in base]
    w1 = list(range(1, 12))
    s1 = sum(x*y for x, y in zip(a, w1))
    k = s1 % 11
    if k >= 10:
        w2 = [3,4,5,6,7,8,9,10,11,1,2]
        s2 = sum(x*y for x, y in zip(a, w2))
        k = s2 % 11
        if k >= 10:
            k = 0
    return k

def main():
    try:
        iin = input().strip()
        if len(iin) == 11:
            print(control_digit(iin))
        elif len(iin) == 12:
            k = control_digit(iin)
            print("ВЕРНО" if int(iin[-1]) == k else f"НЕВЕРНО {k}")
        else:
            raise ValueError("ИИН должен содержать 11 или 12 цифр")
    except ValueError as e:
        print(f"Ошибка: {e}")
    except Exception as e:
        print(f"Неожиданная ошибка: {e}")

if __name__ == "__main__":
    main()