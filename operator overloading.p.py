'''
#unary operator overloading
class unary :
    def __init__ (self, x) :
        self.x=x
    def __add__ (self, other) :
        self.x=self.x*10
        return self.x
u=unary(50)
print(u+u)
#binary operator overloading
class Point :
    def __init__ (self, x, y) :
        self.x=x
        self.y=y
    def __add__ (self, other) :
        return Point(self.x+other.x, self.y+other.y)
    def __str__ (self) :
        return f"({self.x},{self.y})"
p1=Point(1,2)
p2=Point(3,4)
print(p1+p2)
class Student :
    def __init__ (self, name, roll) :
        self.name=name
        self.roll=roll
    def __eq__ (self, other) :
        return self.roll==other.roll
s1=Student("Satya", 69)
s2=Student("Manga", 69)
print(s1==s2)
'''
