class Student:
  def __init__(self, name, marks):
    self.name = name
    self.marks = marks
  def is_passed (self):
    mean = sum(self.marks)/len(self.marks)
    return True if mean > 50 else False