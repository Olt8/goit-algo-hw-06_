from collections import UserDict

class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)


class Name(Field):
    # реалізація класу
    def __init__(self, value):
        if len(value) == 0:
            raise ValueError("Name cannot be empty")
        else:
            super().__init__(value)


class Phone(Field):

    # реалізація класу

    def __init__(self, value):
        if len(value) != 10 or not value.isdigit():
            raise ValueError("Phone number must be 10 digits")
        else:
            super().__init__(value)


class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []

    # реалізація класу

    def __str__(self):
        return f"Contact name: {self.name.value}, phones: {'; '.join(p.value for p in self.phones)}"

    def add_phone(self, phone):
        #Adding phone to existing Record
        self.phones.append(Phone(phone))

    def edit_phone(self, phone_old, phone_new):
        #Changing the phone_old to phone_new in existing Record
        ind = self._find_phone(phone_old)
        if ind > -1:
            self.phones[ind] = Phone(phone_new)
        else:
            raise ValueError(f"Phone number {phone_old} not found")

    def remove_phone(self, phone):
        #Removing phone from the Record
        ind = self._find_phone(phone)
        if ind > -1:
            del self.phones[ind]

    def _find_phone(self, phone):
        #Auxiliary function to find the phone in the Record; returns phone index in the phones list
        for p in self.phones:
            if p.value == phone:
                return self.phones.index(p)
        return  -1

    def find_phone(self, phone):
        # Main function to find the phone in the Record; returns phone value from the phones list
        ind = self._find_phone(phone)
        if ind > -1:
            return self.phones[ind]
        else:
            return None


class AddressBook(UserDict):

    # реалізація класу

    def __str__(self):
        return f'Address book:\n {'\n '.join(rec.__str__() for rec in self.data.values())}'

    def add_record(self, rec: Record):
        #Adding record to the AddressBook dictionary; key is Record.name, value is Record.value
        key = rec.name.value
        self.data[key] = rec

    def find(self, name):
        #Finding the record by name
        if name in self.data.keys():
            return self.data[name]
        else:
            return None

    # def edit_record(self, rec: Record, phone_old, phone_new):
    #     rec.edit_phone(phone_old, phone_new)

    def delete(self, name):
        #Deleting the record by name
        if name in self.data.keys():
            del self.data[name]
        else:
            print(f'Name {name} not found')

#USAGE

# Створення запису для John
john_record = Record("John")
john_record.add_phone("1234567890")
john_record.add_phone("5555555555")

# print(john_record)
# print(john_record.find_phone("5555555555"))
# john_record.remove_phone("1234567890")
# print(john_record)

# Створення нової адресної книги
book = AddressBook()
book.add_record(john_record)

# Створення та додавання нового запису для Jane
jane_record = Record("Jane")
jane_record.add_phone("9876543210")
book.add_record(jane_record)

# Виведення всіх записів у книзі
print(book)

# Знаходження та редагування телефону для John
john = book.find("John")
john.edit_phone("1234567890", "1112223333")
print(john)  # Виведення: Contact name: John, phones: 1112223333; 5555555555

# Пошук конкретного телефону у записі John
found_phone = john.find_phone("5555555555")
print(f"{john.name}: {found_phone}")  # Виведення: John: 5555555555

# Видалення запису Jane
book.delete("Jane")
print(book)

