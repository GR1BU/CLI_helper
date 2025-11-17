from models import Record
from utils import input_error

@input_error
def add_contact(args, book):
    name, phone, *_ = args
    record = book.find(name)
    message = "Contact updated."
    if record is None:
        record = Record(name)
        book.add_record(record)
        message = "Contact added."
    if phone:
        record.add_phone(phone)
    return message

@input_error
def change_phone(args, book):
    name, old, new, *_ = args
    record = book.find(name)
    if record:
        record.edit_phone(old, new)
        return "Phone changed."
    else:
        raise KeyError

@input_error
def show_phone(args, book):
    name, *_ = args
    record = book.find(name)
    if record:
        return "; ".join(p.value for p in record.phones)
    else:
        raise KeyError

@input_error
def add_birthday(args, book):
    name, bday, *_ = args
    record = book.find(name)
    if record:
        record.add_birthday(bday)
        return "Birthday added."
    else:
        raise KeyError

@input_error
def show_birthday(args, book):
    name, *_ = args
    record = book.find(name)
    if record and record.birthday:
        return record.birthday.value.strftime("%d.%m.%Y")
    else:
        return "Birthday not set."

def show_all(args, book):
    return str(book)

def upcoming_birthdays(args, book):
    upcoming = book.get_upcoming_birthdays()
    if upcoming:
        return "\n".join(f"{u['name']} -> {u['birthday']}" for u in upcoming)
    return "No birthdays in the next 7 days."
