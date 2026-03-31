from queue import Queue
import random
import time


request_queue = Queue()
request_counter = 1


def generate_request() -> None:
    """Створює нову заявку та додає її до черги."""
    global request_counter

    request = {
        "id": request_counter,
        "client": f"Client_{random.randint(100, 999)}",
        "issue": random.choice(
            [
                "Не вмикається пристрій",
                "Проблема з екраном",
                "Заміна батареї",
                "Налаштування програмного забезпечення",
                "Проблема з мережею",
            ]
        ),
    }

    request_queue.put(request)
    print(f"Нова заявка додана до черги: {request}")
    request_counter += 1


def process_request() -> None:
    """Обробляє заявку з черги, якщо вона не порожня."""
    if not request_queue.empty():
        request = request_queue.get()
        print(f"Обробка заявки: {request}")
    else:
        print("Черга пуста, немає заявок для обробки.")


def main() -> None:
    """Головний цикл програми."""
    print("Система обробки заявок запущена.\n")

    for _ in range(10):
        action = random.choice(["generate", "process"])

        if action == "generate":
            generate_request()
        else:
            process_request()

        time.sleep(1)

    print("\nФінальна обробка залишку черги:")
    while not request_queue.empty():
        process_request()
        time.sleep(1)

    print("\nРоботу програми завершено.")


if __name__ == "__main__":
    main()