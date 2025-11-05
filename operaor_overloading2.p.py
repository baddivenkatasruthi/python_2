class Student:
    def __init__(self,name,roll):
        self.name=name
        self.roll=roll
    def __eq__(self,other):
        return self.roll==other.roll
s1=Student("Anil",101)
s2=Student("Ravi",101)
print(s1==s2)
