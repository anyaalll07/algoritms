import itertools

def bool_to_text(value: bool) -> str:
    return "Истина" if value else "Ложь"


def evaluate(expr: str, vars_values: dict) -> bool:
    # Подставляем значения переменных (A, B, C...)
    for k, v in vars_values.items():
        expr = expr.replace(k, "1" if v else "0")

    # Упрощаем выражение поэтапно

    # Отрицание (!)
    while "!" in expr:
        index = expr.find("!")
        if index + 1 < len(expr):
            next_char = expr[index + 1]
            if next_char in ("0", "1"):
                replacement = "0" if next_char == "1" else "1"
                expr = expr[:index] + replacement + expr[index + 2:]

    # Импликация (->)
    while "->" in expr:
        index = expr.find("->")
        left = expr[index - 1]
        right = expr[index + 2]
        result = (left != "1") or (right == "1")
        expr = expr[:index - 1] + ("1" if result else "0") + expr[index + 3:]

    # Эквивалентность (==)
    while "==" in expr:
        index = expr.find("==")
        left = expr[index - 1]
        right = expr[index + 2]
        result = (left == right)
        expr = expr[:index - 1] + ("1" if result else "0") + expr[index + 3:]

    # И (&&)
    while "&&" in expr:
        index = expr.find("&&")
        left = expr[index - 1]
        right = expr[index + 2]
        result = (left == "1") and (right == "1")
        expr = expr[:index - 1] + ("1" if result else "0") + expr[index + 3:]

    # ИЛИ (||)
    while "||" in expr:
        index = expr.find("||")
        left = expr[index - 1]
        right = expr[index + 2]
        result = (left == "1") or (right == "1")
        expr = expr[:index - 1] + ("1" if result else "0") + expr[index + 3:]

    expr = expr.replace("(", "").replace(")", "")
    return "1" in expr


def main():
    n = int(input("Введите количество переменных (от 2 до 3): ") or "2")
    letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    vars_list = [letters[i] for i in range(n)]

    print("\nВведите логическое выражение:")
    print("Используйте: &&, ||, !, ==, ->")
    print("Пример: (!A || B) && C")
    expression = input("\nВведите выражение: ") or "(A && B)"

    print(f"\nТаблица истинности для вашего выражения: {expression}\n")
    print("\t".join(vars_list) + "\tРезультат")

    for combo in itertools.product([False, True], repeat=n):
        values = dict(zip(vars_list, combo))
        for v in vars_list:
            print(bool_to_text(values[v]), end="\t")
        result = evaluate(expression, values)
        print(bool_to_text(result))


if __name__ == "__main__":
    main()
