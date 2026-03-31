from collections import deque


def is_palindrome(text: str) -> bool:
    """
    Перевіряє, чи є рядок паліндромом.
    Ігнорує пробіли та регістр.
    """
    cleaned_text = "".join(char.lower() for char in text if char != " ")
    char_deque = deque(cleaned_text)

    while len(char_deque) > 1:
        if char_deque.popleft() != char_deque.pop():
            return False

    return True


def main() -> None:
    test_strings = [
        "Козак з казок",
        "Аргентина манить негра",
        "А роза упала на лапу Азора",
        "Не паліндром",
        "Level",
    ]

    for text in test_strings:
        result = is_palindrome(text)
        print(f'"{text}" -> {"Паліндром" if result else "Не паліндром"}')


if __name__ == "__main__":
    main()