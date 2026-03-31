def is_balanced(expression: str) -> bool:
    """
    Перевіряє, чи є розділювачі в рядку симетричними.
    Використовується стек.
    """
    stack = []
    pairs = {
        ")": "(",
        "]": "[",
        "}": "{",
    }

    for char in expression:
        if char in "([{":
            stack.append(char)
        elif char in ")]}":
            if not stack or stack[-1] != pairs[char]:
                return False
            stack.pop()

    return len(stack) == 0


def main() -> None:
    test_expressions = [
        "( ){[ 1 ]( 1 + 3 )( ){ }}",
        "( 23 ( 2 - 3);",
        "( 11 }",
        "{[()()]}",
        "([)]",
    ]

    for expr in test_expressions:
        result = "Симетрично" if is_balanced(expr) else "Несиметрично"
        print(f"{expr}: {result}")


if __name__ == "__main__":
    main()