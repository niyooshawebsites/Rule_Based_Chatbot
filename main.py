import re, random
import colorama
from colorama import Fore
import json

with open("data.json", "r") as file:
    data = json.load(file)

destinations = data["destinations"]
jokes = data["jokes"]

colorama.init(autoreset=True)

# Helper function to normalize the input (remove extra spaces, make it lower case)
def normalize_input(text):
    return re.sub(r"\s+", " ", text.strip().lower())

# provide travel recommendation function(recursive if the user rejects suggestion)
def recommend():
    print(f"{Fore.CYAN} TravelBot: Beaches, Mountains or Cities? ")
    preference = input(f"{Fore.YELLOW} You: ")
    preference = normalize_input(preference)

    if preference in destinations:
        suggestion = random.choice(destinations[preference])
        print(f"{Fore.GREEN} TravelBot: How about {suggestion}? ")
        print(f"{Fore.CYAN} TravelBot: Did you like it? (yes/no) ")
        answer = input(f"{Fore.YELLOW} You: ")
        answer = normalize_input(answer)

        if answer == 'yes':
            print(f"{Fore.GREEN} TravelBot: Awesome! Enjoy {suggestion}!")
        elif answer == 'no':
            print(f"{Fore.RED} TravelBot: Let's try another.")
            recommend()
        else:
            print(f"{Fore.RED} TravelBot: I will suggest again.")
            recommend()
    else:
        print(f"{Fore.RED} Sorry. I don't have that type of destination")
        recommend()

# offer packing tips based on destinations and durations
def packing_tips():
    print(f"{Fore.CYAN} TravelBot: Where to? ")
    location = input(f"{Fore.YELLOW} You: ")
    location = normalize_input(location)
    print(f"{Fore.CYAN} TravelBot: For How many days? ")
    days = normalize_input(input(f"{Fore.YELLOW} You: "))

    print(f"{Fore.GREEN} TravelBot: Packing tips for {days} days in {location}: ")
    print(f"{Fore.GREEN} - Pack versatile clothes")
    print(f"{Fore.GREEN} - Bring chargers/adapters")
    print(f"{Fore.GREEN} - Check weather forecast")

# tell a random joke
def tell_joke():
    print(f"{Fore.CYAN} TravelBot: {random.choice(jokes)}")

# display help menu
def show_help():
    print(f"{Fore.MAGENTA} TravelBot: I can: ")
    print(f"{Fore.GREEN} - Suggest travel spots (say 'recommendation') ")
    print(f"{Fore.GREEN} - Offer packing tips (say 'packing') ")
    print(f"{Fore.GREEN} - Tell a joke (say 'joke') ")
    print(f"{Fore.CYAN} Type 'exit' or 'bye' to end")

# main chat loop
def chat():
    print(f"{Fore.CYAN} Hello I am TravelBot.")
    user_name = input("What is your name? ")

    if not user_name:
        print(f"{Fore.RED} Please share your name.")
        chat()

    user_name = user_name.strip()
    print(f"Nice to meet you, {user_name}")

    show_help()

    while True:
        user_input = normalize_input(input(f"{Fore.YELLOW} {user_name}: "))

        if 'recommend' in user_input or 'suggest' in user_input or 'recommendation' in user_input:
            recommend()
        elif 'pack' in user_input or 'tips' in user_input:
            packing_tips()
        elif 'joke' in user_input or 'funny' in user_input:
            tell_joke()
        elif 'exit' in user_input or 'bye' in user_input:
            print(f"{Fore.CYAN} TravelBot: Save Travel. GoodBye!")
            break
        else:
            print("TravelBot: Could you rephrase? ")

# run the chatbot
if __name__ == "__main__":
    chat()

