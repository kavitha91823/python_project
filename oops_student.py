#without constructor
class student:
  name = "surya"
  marks = 80
s1 = student()
  print(s1.name)
  print(s1.marks)
#with constructor
class student:
  def __init__(self,name,marks):
     self.name = name
     self.marks = marks
  s1 = student("surya",80)
  s2 = student("jai",50)
    print(s1.name)
    print(s1.marks)
