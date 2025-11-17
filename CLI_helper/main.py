from models import AddressBook
from handlers import *
from utils import save_data, load_data

COMMANDS = {
    "add": add_contact,
    "change": change_phone,
    "phone": show_phone,
    "all": show_all,
    "add-birthday": add_birthday,
    "show-birthday": show_birthday,
    "birthdays": upcoming_birthdays,
}

def parse_input(user_input):
    parts = user_input.strip().split()
    command = parts[0].lower()
    args = parts[1:]
    return command, args

def main():
    book = load_data()
    print("Welcome to Personal Assistant!")
    while True:
        user_input = input("Enter command: ")
        command, args = parse_input(user_input)
        if command in ["exit", "close"]:
            save_data(book)
            print("Good bye!")
            break
        elif command == "hello":
            print("How can I help you?")
        elif command in COMMANDS:
            print(COMMANDS[command](args, book))
        else:
            print("Invalid command.")

if __name__ == "__main__":
    main()
