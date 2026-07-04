import re, random
from colorama import Fore, init

#Initialize Colorama(autoreset ensures each print resets after use)
init(autoreset=True)

destinations = {
    "beaches": ["Bali", "Maldives", "Phuket"],
    "mountains": ["SwissAlps", "Rocky Mountains."],
    "cities": ["Tokyo", "Paris", "Delhi"],
}

jokes = [
    "Why do Java programmers wear glasses? Because they can't C#."
    "Why did the computer go to a doctor? Because it had a Virus!"
    "Why do travellers always feel warm? Because of the hot spots."
]

def normalize_input(text):
    return re.sub(r"\s+", "  " ,text.strip().lower())

def recommend ():
    print(Fore.CYAN + "TravelBot: Beaches, mountains or cities?")
    preference = input(Fore.YELLOW + "You: ")
    preference = normalize_input(preference)

    if preference in destinations:
        suggestions = random.choice(destinations[preference])
        print(Fore.GREEN + f"TravelBot: How about {suggestions}?")
        print(Fore.CYAN + "TravelBot Do you like it? (yes/no)")
        answer = input(Fore.YELLOW + "You :").lower()

        if answer == "yes":
            print(Fore.GREEN + f"TravelBot: Awesome! Enjoy{suggestions}!")
            
        elif answer == "no":
            print(Fore.RED + "TravelBot: Let`s try another")
            recommend()
        else:
            print(Fore.RED + "TravelBot: I`ll suggest again.")
            recommend()
def packing_tips():
    print(Fore.CYAN + "TravelBot: Where to?")
    location = normalize_input(input(Fore.YELLOW + "You: "))
    print(Fore.CYAN + "TravelBot: How many days?")
    days = input(Fore.YELLOW + "You: ")

    print(Fore.GREEN + f"TravelBot: Packing tips for {days} days in {location}:")
    print(Fore.GREEN + "- Pack versatile clothes.")
    print(Fore.GREEN + "- Bring chargers/adapters.")
    print(Fore.GREEN + "- Check the weather forecast.")
    

    print(Fore.RED + "TravelBlob : Sorry, I don`t have that type of destination")
    recommend()
    print(Fore.CYAN + "TravelBot: Where to?")
    location = normalize_input(input(Fore.YELLOW + "You: "))
    print(Fore.CYAN + "TravelBot: How many days?")
    days = input(Fore.YELLOW + "You: ")

    print(Fore.GREEN + f"TravelBot: Packing tips for {days} days in {location}:")
    print(Fore.GREEN + "- Pack versatile clothes.")
    print(Fore.GREEN + "- Bring chargers/adapters.")
    print(Fore.GREEN + "- Check the weather forecast.")

# Tell a random joke
def tell_joke():
    print(Fore.YELLOW + f"TravelBot: {random.choice(jokes)}")


def show_help():
    print(Fore.MAGENTA + "\nI can:")
    print(Fore.GREEN + "- Suggest travel spots (say 'recommendation')")
    print(Fore.GREEN + "- Offer packing tips (say 'packing')")
    print(Fore.GREEN + "- Tell a joke (say 'joke')")
    print(Fore.CYAN + "Type 'exit' or 'bye' to end.\n")


def chat():
    print(Fore.CYAN + "Hello! I'm TravelBot.")
    name = input(Fore.YELLOW + "Your name? ")
    print(Fore.GREEN + f"Nice to meet you, {name}!")

    show_help()

    while True:
        user_input = input(Fore.YELLOW + f"{name}: ")
        user_input = normalize_input(user_input)

        if "recommend" in user_input or "suggest" in user_input:
            recommend()
        elif "pack" in user_input or "packing" in user_input:
          packing_tips()
        elif "joke" in  user_input or "funny" in user_input:
            tell_joke()
        elif "help" in user_input:
            show_help()
        elif "exit" in user_input or "bye" in user_input:
            print(Fore.CYAN + "TravelBot: Safe travels! Goodbye!")
            break
        else:
            print(Fore.RED + "TravelBot: Could you rephrase?")


if __name__ == "__main__":
    chat()





    





