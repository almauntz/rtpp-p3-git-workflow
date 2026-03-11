import random
import time
import os


def main():
    # pseudo-slucajni generator brojeva
    random.seed(time.time() + os.getpid())

    secret = random.randint(0, 255)

    print("Zamislio sam broj između 0 i 255...")
    guess = None

    while guess != secret:
        guess = int(input("Koji broj sam zamislio? "))

        if guess > secret:
            print("Manji")
        elif guess < secret:
            print("Veći")

    print("Tačno! Kraj igre.")


if __name__ == "__main__":
    main()