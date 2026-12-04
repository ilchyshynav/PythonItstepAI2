import random
NAME = "Tony"
STYLE = "friendly"

JOKES = [
    "Why is DARK spelled with a K, and not C? Because you can not C in the dark",
    "How many lips does a flower have? Tu-lips",
    "How did the barber win the race? He knew a short-cut"
    ]
MOTIVATION = [
    "You`re doing a great job!"
    "You are on the right path!",
    "Do not stop and you will get anything you want!"
]
GREETINGS = [
    "There you are!",
    "Hi, glad to se ya",
    "Sup, user!"
]
HRY = [
    "Ready to work!"
    "Feeling ambitious!",
    "Working hard!!",
    "A bit tired, but still feeling happy!",
    "I'm doing great, thanks for asking!",
    "Never been better!"
]

print(f"{NAME}: Hi! I am your {STYLE} assistant")
print("(Write down EXIT if you want to finish)")

while True:
    user_text = input("You: ").lower()

    if user_text == "exit":
        print(f"{NAME}: Goodbye!")
        break
    elif "hello" in user_text:
        print(f"{NAME}: {random.choice(GREETINGS)}")
    elif "joke" in user_text:
        print()
    elif "film" in user_text:
        print(f"{NAME}: Hm... Narnia, is really good! Especially part 3, it is my favourite!")
    elif "word guess" in user_text:
        print(f"{NAME}: guess a word by emojis - 🖱️ 🔑 🦶(toe)")
    elif "sing a song" in user_text:
        print(f"{NAME}: Am I dreaming, or did you just kiss me? You don`t know it, but you already miss me ... 🎵 (Watermelon - John + Jane Q. Public)")
    elif "how are you" in user_text:
        print(f"{NAME}: {random.choice(HRY)}")
    elif "motivate me" in user_text:
        print(f"{NAME}: {random.choice(MOTIVATION)}")
    else:
        print(f"{NAME}: ...")