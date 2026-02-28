from collections import UserDict
import re

class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)

class Name(Field):
    def __init__(self, value):
        super().__init__(value)
    
    def __str__(self):
        return f"Contact name: {self.value.capitalize()}"
    

class Phone(Field):
    def __init__(self, value):
        super().__init__(self.normalize_phone(value))

    @staticmethod
    def normalize_phone(phone_number):
        if not isinstance(phone_number, str):
            phone_number = '' if phone_number is None else str(phone_number)

        cleaned = phone_number.strip()
        has_plus = cleaned.startswith('+')
        digits = re.sub(r"\D", "", cleaned)

        if len(digits) < 10:
            raise ValueError("Phone number must contain at least 10 digits.")

        if not digits:
            raise ValueError("Phone number must contain digits.")

        if has_plus:
            return '+' + digits

        if digits.startswith('380'):
            return '+' + digits

        return '+38' + digits
    

class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []

    def add_phone(self, phone):
        self.phones.append(Phone(phone))

    def remove_phone(self, phone):
        self.phones = [p for p in self.phones if p.value != phone]

    def edit_phone(self, old_phone, new_phone):
        for p in self.phones:
            if p.value == Phone.normalize_phone(old_phone):
                p.value = Phone.normalize_phone(new_phone)
                return True
        return False

    def find_phone(self, phone):
        normalized_phone = Phone.normalize_phone(phone)
        if any(p.value == normalized_phone for p in self.phones):
            return normalized_phone

    def __str__(self):
        return f"Contact name: {self.name.value}, phones: {'; '.join(p.value for p in self.phones)}"

class AddressBook(UserDict):
    def add_record(self, record):
        self.data[record.name.value] = record

    def find(self, name):
        return self.data.get(name)
    
    def delete(self, name):
        if name in self.data:
            del self.data[name]

if __name__ == "__main__":
    try:
            # Створення нової адресної книги
        book = AddressBook()

        # Створення запису для John
        john_record = Record("John")
        john_record.add_phone("1234567890")
        john_record.add_phone("5555555555")

        # Додавання запису John до адресної книги
        book.add_record(john_record)

        # Створення та додавання нового запису для Jane
        jane_record = Record("Jane")
        jane_record.add_phone("9876543210")
        book.add_record(jane_record)

        # Виведення всіх записів у книзі
        for name, record in book.data.items():
            print(record)

        # Знаходження та редагування телефону для John
        john = book.find("John")
        john.edit_phone("1234567890", "1112223333")

        print(john)  # Виведення: Contact name: John, phones: 1112223333; 5555555555

        # Пошук конкретного телефону в записі John
        found_phone = john.find_phone("5555555555")
        print(f"{john.name}: {found_phone}")  # Виведення: 5555555555

        # Видалення запису Jane
        book.delete("Jane")
    except ValueError as e:
        print(f"Error: {e}")