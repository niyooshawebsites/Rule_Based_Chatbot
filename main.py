import re, random
import colorama
from colorama import Fore

colorama.init(autoreset=True)

def normalize_input(text):
    return re.sub(r"\s+", " ", text.strip().lower())

def chat():
    print(f"{Fore.CYAN} Hello I am Travelo.")
    user_name = input("What is your name? ")

    if not user_name:
        print(f"{Fore.RED} Please share your name.")
        continue

    user_name = normalize_input(user_name)

while True:
    chat()

if __name__ == "__main__":
    chat()

