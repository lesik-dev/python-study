import requests
import json
import logging
from pathlib import Path

url = "https://jsonplaceholder.typicode.com/posts/1"


def settings_logging():
    BASE_DIR = Path(__file__).resolve().parent
    LOG_FILE = BASE_DIR / "app.log"
    JSON_FILE = BASE_DIR / "post.json"

    logging.basicConfig(
        format="%(asctime)s - %(levelname)s - %(message)s",
        filemode="a",
        filename=LOG_FILE,
        encoding="utf-8",
        level=logging.INFO
    )

    return JSON_FILE


def get_response():
    logging.info("Починається запит до API")

    response = requests.get(url, timeout=10)
    response.raise_for_status()

    logging.info("Перевіряємо статус сервера")
    print(response.status_code)
    logging.info("Виводимо статус API сервера")

    data = response.json()
    logging.info("Запит успішно виконаний")

    return data


def save_json(data, file_path):
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)

    logging.info("Дані успішно збережені")


def read_json(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        result2 = json.load(file)

    result3 = json.dumps(result2, indent=4, ensure_ascii=False)
    print(result3)


def main():
    json_path = settings_logging()
    final = get_response()
    save_json(final, json_path)
    read_json(json_path)


try:
    main()

except requests.exceptions.Timeout:
    print("Сервер не відповів")
    logging.error("Сервер не відповів")

except requests.exceptions.RequestException as e:
    print(f"Виникла помилка! {e}")
    logging.exception("Виникла помилка!")

except FileNotFoundError:
    print("Файл не знайдено!")
    logging.error("Файл не знайдено")

except PermissionError:
    print("Немає дозволу на читання або запис у файл!")
    logging.exception("Немає дозволу на читання або запис у файл!")

except json.JSONDecodeError:
    print("Файл містить некоректний JSON")
    logging.exception("Файл містить некоректний JSON")
