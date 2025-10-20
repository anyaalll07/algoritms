def build_bad_char_table(pattern: str) -> dict:
    """Создаёт таблицу плохих символов для алгоритма Бойера–Мура."""
    table = {}
    length = len(pattern)
    for i in range(length - 1):
        table[pattern[i]] = length - i - 1
    return table


def boyer_moore_search(text: str, pattern: str, case_sensitive: bool) -> int:
    """Ищет подстроку в тексте с помощью алгоритма Бойера–Мура."""
    if not case_sensitive:
        text = text.lower()
        pattern = pattern.lower()

    n = len(text)
    m = len(pattern)
    if m == 0:
        return 0

    bad_char_table = build_bad_char_table(pattern)
    shift = 0

    while shift <= n - m:
        j = m - 1

        # Сравниваем символы справа налево
        while j >= 0 and pattern[j] == text[shift + j]:
            j -= 1

        if j < 0:
            return shift  # найдено совпадение
        else:
            bad_char = text[shift + j]
            jump = bad_char_table.get(bad_char, m)
            shift += max(1, jump)

    return -1  # совпадение не найдено


def main():
    strings = []
    print("Введите строки (пустая строка для продолжения):")
    while True:
        s = input()
        if s == "":
            break
        strings.append(s)

    pattern = input("Введите подстроку для поиска: ")

    case_choice = input("Чувствительный к регистру поиск? (y/n): ").lower()
    case_sensitive = case_choice == "y"

    for i, s in enumerate(strings, start=1):
        index = boyer_moore_search(s, pattern, case_sensitive)
        if index != -1:
            print(f"Подстрока найдена в строке {i} на позиции {index}")
        else:
            print(f"Подстрока не найдена в строке {i}")


if __name__ == "__main__":
    main()
