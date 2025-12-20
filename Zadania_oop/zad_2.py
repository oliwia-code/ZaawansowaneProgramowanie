# Zadanie 2

class Library:
    def __init__(self, city, street, zip_code, open_hours: str, phone):
        self.city = city
        self.street = street
        self.zip_code = zip_code
        self.open_hours = open_hours
        self.phone = phone

    def __str__(self):
        return f'Library: {self.city} {self.street} {self.zip_code}, tel. {self.phone}, open hours: {self.open_hours}'


class Employee:
    def __init__(self, first_name, last_name, hire_date, birth_date, city, street, zip_code, phone):
        self.first_name = first_name
        self.last_name = last_name
        self.hire_date = hire_date
        self.birth_date = birth_date
        self.city = city
        self.street = street
        self.zip_code = zip_code
        self.phone = phone

    def __str__(self):
        return (
            f'Employee:{self.first_name} {self.last_name}, date of birth: {self.birth_date}, date of hire: '
            f'{self.hire_date},{self.city} {self.street} {self.zip_code}, tel. {self.phone}')


class Book:
    def __init__(self, library, publication_date, author_name, author_surname, number_of_pages):
        self.library = library
        self.publication_date = publication_date
        self.author_name = author_name
        self.author_surname = author_surname
        self.number_of_pages = number_of_pages

    def __str__(self):
        return (
            f'Book: {self.library.city} {self.library.street} {self.library.zip_code}, {self.publication_date}, '
            f'{self.author_name} {self.author_surname}, {self.number_of_pages} pages')


class Order:
    def __init__(self, employee, student, books: list, order_date):
        self.employee = employee
        self.student = student
        self.books = books
        self.order_date = order_date

    def __str__(self):
        books_str = '; '.join([str(i) for i in self.books])
        return (
            f'Order: [employee - {self.employee.first_name} {self.employee.last_name}], [student - {self.student}, '
            f'{self.order_date}], [books: -{books_str}]')


l1 = Library('City1', 'Street1', '01-123', '8:00 - 14:00', '123 456 789')
l2 = Library('City2', 'Street2', '12-345', '9:00 - 13:00', '987 654 321')
e1 = Employee('Name1', 'Surname1', '31.12.2024', '12.05.1999', 'City1', 'Street1', '01-123', '123 123 123')
e2 = Employee('Name2', 'Surname2', '01.05.2023', '11.03.2001', 'City2', 'Street2', '11-125', '555 123 123')
e3 = Employee('Name3', 'Surname3', '04.11.2022', '05.12.1998', 'City3', 'Street3', '12-143', '157 123 978')
b1 = Book(l1, '12.12.2012', 'Name1', 'Surname1', 100)
b2 = Book(l1, '01.11.1989', 'Name2', 'Surname2', 200)
b3 = Book(l1, '09.03.1999', 'Name3', 'Surname3', 300)
b4 = Book(l2, '25.08.2014', 'Name4', 'Surname4', 400)
b5 = Book(l2, '05.12.2005', 'Name5', 'Surname5', 500)
o1 = Order(e1, 'Student1', [b1, b2, b3], '12.12.2025')
o2 = Order(e2, 'Student2', [b4, b5], '12.12.2025')

print(o1)
print(o2)
