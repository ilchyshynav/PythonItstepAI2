import random
import time

NAME = "Tony"
DELAY = 0.03

CHECK_BALANCE = [
    "You can check your balance by dialing *111# on your phone.",
    "Open the My Kyivstar application to see your current balance.",
    "You can easily check your account balance using the Kyivstar mobile app.",
    "Dial *111# and follow the instructions on your screen.",
    "Your current balance is available in your My Kyivstar personal account."
]

GREETINGS = {
    "fresh": ["Hello! Welcome to Kyivstar support. How can I help you today?"],
    "professional": ["Welcome to Kyivstar! How may I assist you with our mobile services?"],
    "happy": ["Hi! Thank you for choosing Kyivstar. What can I do for you?"]
}

INTERNET = [
    "Please check whether mobile data is enabled on your phone.",
    "Try restarting your smartphone and reconnecting to the internet.",
    "Make sure you have enough balance and an active internet package.",
    "Check your network signal and mobile internet settings.",
    "If the problem continues, please contact Kyivstar technical support."
]

TOP_UP = [
    "You can find your current tariff in the My Kyivstar application.",
    "Open the app and check the tariff information section.",
    "Your active tariff plan is displayed in your personal account.",
    "You can check your tariff through Kyivstar's official website.",
    "The My Kyivstar application provides detailed information about your tariff."
]

MOOD = random.choice(list(GREETINGS))

TOPICS = {
    "exit": ["exit", "stop", "bye", "goodbye"],
    "help": ["help", "what can you do?", "sos"],
    "greeting": ["good evening", "good morning", "good afternoon", "hi", "hello"],
    "balance": ["balance", "check balance", "my account balance", "how much money"],
    "top up": ["top up", "recharge", "add money", "refill"],
    "internet": ["internet", "mobile data", "no internet", "internet problem"],
    "tariff": ["tariff", "my tariff", "tariff plan", "current plan"]
}

TARIFF = [
    "You can check your active tariff plan in the My Kyivstar application.",
    "Open the My Kyivstar app and go to the Tariffs section to view your plan.",
    "You can view your current tariff in your Kyivstar personal account.",
    "Check your tariff details on the official Kyivstar website or mobile app.",
    "Your current tariff plan information is available in the My Kyivstar app."
]


def say(text):
    print(f"{NAME}: ", end="", flush=True)
    for ch in text:
        print(ch, end="", flush=True)
        time.sleep(DELAY)
    print()


def analyze(user_text):
    text = user_text.lower()
    for topic, words in TOPICS.items():
        for word in words:
            if word in text:
                return topic
    return "unknown"


def do_greeting():
    return random.choice(GREETINGS[MOOD])


def do_check_balance():
    return random.choice(CHECK_BALANCE)


def do_internet():
    return random.choice(INTERNET)


def do_top_up():
    return random.choice(TOP_UP)


def do_tariff():
    return random.choice(TARIFF)


def do_help():
    return "I can help you with: greetings, checking your balance, topping up your account, mobile internet, and tariff plans."


ACTIONS = {
    "greeting": do_greeting,
    "balance": do_check_balance,
    "top up": do_top_up,
    "internet": do_internet,
    "tariff": do_tariff,
    "help": do_help,
}


def main():
    say(f"Hello! I'm {NAME}, your Kyivstar virtual assistant. Our mood today is {MOOD}.")
    say("Write HELP to see what I can help you with.")
    while True:
        user_text = input("You: ")
        topic = analyze(user_text)
        if topic == "exit":
            say("Thank you for contacting Kyivstar! Have a wonderful day!")
            break
        action = ACTIONS.get(topic)
        if action:
            say(action())
        else:
            say("I'm sorry, I don't understand. Please ask me about your balance, top up, internet, or tariff. Write HELP for assistance.")


if __name__ == "__main__":
    main()
