import re, random
from colorama import Fore, init

init(autoreset=True)

destinations = {
    "beaches": ["Bali", "Maldives", "Phuket"],
    "mountains": ["Swiss Alps", "Rocky Mountains", "Himalayas"],
    "cities": ["Tokyo", "Paris", "New York"]
}

jokes = [
    "Why don't programmers like nature? Too many bugs!",
    "Why did the computer go to the doctor? Because it had a virus!",
    "Why do travelers always feel warm? Because of all their hot spots!"
]

def clean(text):
    return re.sub(r"\s+", " ", text.strip().lower())

def recommend():
    while True:
        pref = clean(input(Fore.CYAN + "Beaches, mountains, or cities? "))
        if pref in destinations:
            place = random.choice(destinations[pref])
            ans = clean(input(Fore.GREEN + f"How about {place}? (yes/no) "))
            if ans == "yes":
                print(Fore.GREEN + f"Awesome! Enjoy {place}!")
                break
        else:
            print(Fore.RED + "I don't have that option.")

def packing():
    place = clean(input(Fore.CYAN + "Where to? "))
    days = input(Fore.CYAN + "How many days? ")
    print(Fore.GREEN + f"Packing tips for {days} days in {place}:")
    print("- Pack versatile clothes\n- Bring chargers\n- Check weather")

def joke():
    print(Fore.YELLOW + random.choice(jokes))

def chat():
    print(Fore.CYAN + "Hello! I'm TravelBot.")
    name = input("Your name? ")
    print(Fore.GREEN + f"Nice to meet you, {name}!")

    while True:
        msg = clean(input(f"{name}: "))

        if any(word in msg for word in ["recommend", "suggest"]):
            recommend()
        elif "pack" in msg:
            packing()
        elif "joke" in msg:
            joke()
        elif msg in ["exit", "bye"]:
            print(Fore.CYAN + "Safe travels! Goodbye!")
            break
        else:
            print(Fore.RED + "Type recommend, packing, joke, or exit.")

if __name__ == "__main__":
    chat()