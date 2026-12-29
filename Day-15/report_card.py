# Report card: the class

class Student:
    
    def __init__(self, name):
        self.name = name
        self.marks = []
 
    def add_mark(self, mark):
        self.marks.append(mark)
 
    def average(self):
        return sum(self.marks) / len(self.marks)
    
    def report(self):
        avg = self.average()
        if avg >= 40:
            result = "Pass"
        else:
            result = "Fail"
        print(f"{self.name}: {avg} {result}")

 
s1 = Student("Sita")
s1.add_mark(80)
s1.add_mark(70)
s1.report()      # Sita: 75.0 Pass
s2 = Student("Hari")
s2.add_mark(30)
s2.report()      # Hari: 30.0 Fail


