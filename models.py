
from abc import ABC, abstractmethod


# Abstract Base Class
class LibraryItem(ABC):

    def __init__(self, item_id, title, price):
        self.item_id = item_id
        self.title = title
        self.__price = price
        self.__borrowed = False

    # Getter
    @property
    def price(self):
        return self.__price

    # Setter
    @price.setter
    def price(self, value):
        if value < 0:
            raise ValueError("Price cannot be negative")
        self.__price = value

    @property
    def borrowed(self):
        return self.__borrowed

    @borrowed.setter
    def borrowed(self, value):
        if not isinstance(value, bool):
            raise ValueError("Invalid borrowed status")
        self.__borrowed = value

    # Abstract Methods
    @abstractmethod
    def calculate_fee(self, days):
        pass

    @abstractmethod
    def display_metadata(self):
        pass

    # Magic Methods
    def __str__(self):
        return f"{self.item_id} - {self.title} - Rs.{self.price}"

    def __len__(self):
        return len(self.title)

    def __repr__(self):
        return f"LibraryItem({self.item_id}, {self.title})"

    def __eq__(self, other):
        if not isinstance(other, LibraryItem):
            return NotImplemented
        return self.item_id == other.item_id


# Child Class 1
class Book(LibraryItem):

    def __init__(self, item_id, title, price, author, pages):
        super().__init__(item_id, title, price)
        self.author = author
        self.pages = pages

    def calculate_fee(self, days):
        return days * 2

    def display_metadata(self):
        return f"Author: {self.author}, Pages: {self.pages}"


# Child Class 2
class Magazine(LibraryItem):

    def __init__(self, item_id, title, price, issue):
        super().__init__(item_id, title, price)
        self.issue = issue

    def calculate_fee(self, days):
        return days * 1

    def display_metadata(self):
        return f"Issue Number: {self.issue}"


# Child Class 3
class DigitalMedia(LibraryItem):

    def __init__(self, item_id, title, price, file_type):
        super().__init__(item_id, title, price)
        self.file_type = file_type

    def calculate_fee(self, days):
        return days * 0.5

    def display_metadata(self):
        return f"File Type: {self.file_type}"
