def И(a: bool, b: bool) -> bool:
    return a and b

def ИЛИ(a: bool, b: bool) -> bool:
    return a or b

def НЕ(a: bool) -> bool:
    return not a

def Импликация(a: bool, b: bool) -> bool:
    return (not a) or b

def Эквивалентность(a: bool, b: bool) -> bool:
    return a == b

def В(v: bool) -> str:
    return "ИСТИНА" if v else "ЛОЖЬ"


def main():
    print("Введите значение A (0 или 1): ")
    A = input().strip() == "1"

    print("Введите значение B (0 или 1): ")
    B = input().strip() == "1"

    print()
    print("Результаты логических операций:")
    print(f"A И B = {В(И(A, B))}")
    print(f"A ИЛИ B = {В(ИЛИ(A, B))}")
    print(f"НЕ A = {В(НЕ(A))}")
    print(f"НЕ B = {В(НЕ(B))}")
    print(f"A → B = {В(Импликация(A, B))}")
    print(f"A ↔ B = {В(Эквивалентность(A, B))}")


if __name__ == "__main__":
    main()
