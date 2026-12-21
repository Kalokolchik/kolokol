import random

secret = random.randint(1, 100)
while True:
    guess = input("Угадай число (1–100), или 'стоп': ")
    if guess == "стоп":
        print(f"Было {secret}")
        break
    if not guess.isdigit():
        continue
    guess = int(guess)
    if guess == secret:
        print("🎉 Угадал!")
        break
    print("Больше" if guess < secret else "Меньше")
