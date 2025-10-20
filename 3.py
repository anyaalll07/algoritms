def main():
    print("Введите логическое выражение. Пример: A && !B || C")
    expr = input().strip()

    always_true = True
    always_false = True

    for a in [0, 1]:
        for b in [0, 1]:
            for c in [0, 1]:
                A = a == 1
                B = b == 1
                C = c == 1

                result = False

                # Простая проверка известных выражений
                if expr == "A && !B || C":
                    result = (A and (not B)) or C
                elif expr == "A || !A":
                    result = A or (not A)
                elif expr == "A && !A":
                    result = A and (not A)
                else:
                    print("Выражение не распознано. Используйте A, B, C и операторы &&, ||, !")
                    return

                if result:
                    always_false = False
                else:
                    always_true = False

    if always_true:
        print("Выражение является тавтологией.")
    elif always_false:
        print("Выражение является противоречием.")
    else:
        print("Выражение выполнимо.")


if __name__ == "__main__":
    main()
