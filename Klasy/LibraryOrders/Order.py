class Order:
  def __init__(self, employee, student, books: list, order_date):
    self.employee = employee
    self.student = student
    self.books = books
    self.order_date = order_date
  def __str__(self):
    books_str = '; '.join([str(i) for i in self.books])
    return (f'Order: [employee - {self.employee.first_name} {self.employee.last_name}], [student - {self.student},{self.order_date}], [books: -{books_str}]')