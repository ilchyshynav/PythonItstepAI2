import json
import os
import random
import time
from datetime import datetime


NAME = "Мобильный Оператор"
DELAY = 0.3
USER_FILE = "user.json"
NOTES_FILE = "notes.txt"

TOPICS = {
    "exit": ["вихід", "стоп", "бувай"],
    "help": ["допомога", "help", "що вмієш"],
    "greeting": ["привіт", "вітаю", "добрий день"],
    "time": ["котра година", "скільки часу", "час"],
    "joke": ["жарт", "анекдот", "пожартуй"],
    "set_color": ["запиши колір"],
    "my_color": ["улюблений колір"],
    "set_dish": ["запиши страву"],
    "my_dish": ["улюблена страва"],
    "set_artist": ["запиши виконавця"],
    "my_artist": ["улюблений виконавець"],
    "add_notes": ["запиши", "запам'ятай"],
    "read_notes": ["прочитай мої нотатки", "мої нотатки"],
    "clear_notes": ["очистити нотатки"],
    "my_name": ["моє ім'я", "як мене звати"],
    "favorite": ["моя улюблена тема"]
}


GREETINGS = {
    "бадьорий": ["Привіт привіт! ", "Який тариф хочеш підключити?"],
    "Спокійний": ["Так так, я слухаю", "добрий день."],
    "Веселий": ["Доброго часу суток!, Чим можу допомогти?"],
}

JOKES = [
    "Баг - це не помилка , А фішка ",
    "Чому програмісти люблять темну тему ? Світло притягує баги!",
]


MOOD = random.choice(list(GREETINGS))
USER = {}


def say(text):
    print(f"{NAME}: ", end="")
    for ch in text:
        print(ch, end="", flush=True)
        time.sleep(DELAY)
    print()


def load_user():
    if not os.path.exists(USER_FILE):
        return None
    try:
        with open(USER_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        return None


def save_user():
    with open(USER_FILE, "w", encoding="utf-8") as f:
        json.dump(USER, f, ensure_ascii=False, indent=2)


def first_meeting():
    say("Привіт! Ми ще не знайомі. Як тебе звати?")
    name = input("Ти: ").strip() or "друже"
    USER.update({"name": name, "favorite": None, "dish": None, "artist": None, "visits": 1})
    save_user()
    say(f"Приємно познайомитись, {name}! Я запам'ятаю.")


def do_add_note(user_text):
    parts = user_text.split(maxsplit=1)
    if len(parts) < 2:
        return "Що написати? Напиши: запиши купити хліб"
    stamp = datetime.now().strftime("%d.%m %H:%M")
    with open(NOTES_FILE, "a", encoding="utf-8") as f:
        f.write(f"{stamp} - {parts[1]}\n")
    return "Готово, нотатку збережено."


def do_read_notes(user_text):
    if not os.path.exists(NOTES_FILE):
        return "Нотаток поки немає."
    with open(NOTES_FILE, "r", encoding="utf-8") as f:
        lines = f.read().strip().splitlines()
    if not lines:
        return "Нотаток поки немає."
    numbered = [f"{i}. {ln}" for i, ln in enumerate(lines, 1)]
    return "Твої нотатки:\n" + "\n".join(numbered)


def do_clear_notes(user_text):
    if os.path.exists(NOTES_FILE):
        os.remove(NOTES_FILE)
    return "Нотатки видалено."


def do_greeting(user_text):
    return random.choice(GREETINGS[MOOD]).format(name=USER["name"])


def do_my_name(user_text):
    return f"Тебе звати {USER['name']}."


def do_set_color(user_text):
    say("Який твій улюблений колір?")
    color = input("Ти: ").strip()
    USER["color"] = color
    save_user()
    return "Запам'ятав!"


def do_my_color(user_text):
    color = USER.get("color")
    if not color:
        return "Ще не знаю. Напиши: запиши колір"
    return f"Твій улюблений колір — {color}."


def do_set_dish(user_text):
    say("Яка твоя улюблена страва?")
    dish = input("Ти: ").strip()
    USER["dish"] = dish
    save_user()
    return "Запам'ятав!"


def do_my_dish(user_text):
    dish = USER.get("dish")
    if not dish:
        return "Ще не знаю. Напиши: запиши страву"
    return f"Твоя улюблена страва — {dish}."


def do_set_artist(user_text):
    say("Хто твій улюблений виконавець?")
    artist = input("Ти: ").strip()
    USER["artist"] = artist
    save_user()
    return "Запам'ятав!"


def do_my_artist(user_text):
    artist = USER.get("artist")
    if not artist:
        return "Ще не знаю. Напиши: запиши виконавця"
    return f"Твій улюблений виконавець — {artist}."


def do_favorite(user_text):
    lower_text = user_text.lower()
    if "тема" not in lower_text:
        return "Напиши: моя улюблена тема - космос"
    topic = lower_text.split("тема", 1)[1].strip(" -–:—")
    if not topic:
        return "Напиши: моя улюблена тема - космос"
    USER["favorite"] = topic
    save_user()
    return f"Запам'ятовую: тобі подобається {topic}."


def do_time(user_text=""):
    return "Зараз " + datetime.now().strftime("%H:%M")


def do_joke(user_text=""):
    return random.choice(JOKES)


def do_help(user_text=""):
    return (
        "Вмію: привіт, час, жарт, запиши ..., мої нотатки, запиши страву, улюблена страва, запиши виконавця, улюблений виконавець, запиши колір, улюблений колір."
    )


ACTIONS = {
    "greeting": do_greeting,
    "time": do_time,
    "joke": do_joke,
    "help": do_help,
    "set_color": do_set_color,
    "my_color": do_my_color,
    "set_dish": do_set_dish,
    "my_dish": do_my_dish,
    "set_artist": do_set_artist,
    "my_artist": do_my_artist,
    "add_notes": do_add_note,
    "read_notes": do_read_notes,
    "clear_notes": do_clear_notes,
    "my_name": do_my_name,
    "favorite": do_favorite
}


def analyze(user_text):
    text = user_text.lower()
    for topic, words in TOPICS.items():
        for word in words:
            if word in text:
                return topic
    return "unknown"


def main():
    loaded = load_user()
    if loaded is None:
        first_meeting()
    else:
        USER.update(loaded)
        USER["visits"] = USER.get("visits", 0) + 1
        save_user()
        say(f"З поверненням, {USER['name']}! Візит №{USER['visits']}.")
        if USER.get("favorite"):
            say(f"Пам'ятаю, тобі подобається {USER['favorite']}.")
        if USER.get("dish"):
            say(f"Твоя улюблена страва — {USER['dish']}.")
        if USER.get("artist"):
            say(f"Твій улюблений виконавець — {USER['artist']}.")
        if USER.get("color"):
            say(f"Твій улюблений колір — {USER['color']}.")
    say("Напиши ДОПОМОГА, щоб побачити команди.")
    while True:
        user_text = input("Ти: ")
        topic = analyze(user_text)
        if topic == "exit":
            say("До зустрічі!")
            break
        action = ACTIONS.get(topic)
        if action:
            say(action(user_text))
        else:
            say("Цього я ще не вмію. Напиши ДОПОМОГА")


if __name__ == "__main__":
    main()
