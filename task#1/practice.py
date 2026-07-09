'''def add():
    print ("addition is a+b")
    add() #recursion

add()'''


"""def decorator():
    print("this is for decoration")
    dec()

def dec():
    print("thisisi actually decoration")    

decorator()"""



"""x="shehnaz"

def identity():
    print(x, "is an incredible programmer")

identity()



def Global():
     global y
     y="Farrah"
     print(y,"is a good chemist")
Global()
def both():
    print(x,y, "are best Friends")

both()"""
     
"""#geerating random number
import random
print(random.randrange(1,20))
print(random.randrange(90,100))"""




#looping through string

"""for x in "strawberry":
    print (x)


for x in "shehnaz":
    print(x)"""

"""#to check if specific word is present:

x="this is life, life is so beautiful everytime"
print("so" in x )"""

"""b = "Hello World!"
print(b.replace("o","i"))"""

"""a=34
x=f"my name is john i am {a} kilo gram"
print(x)"""


"""def myfunction():
  return "Have a great day!"

print(myfunction.__name__)


def changecase(func):
  def myinner():
    return func().upper()
  return myinner

@changecase
def myfunction():
  return "Have a great day!"

print(myfunction.__name__)"""

class person():
    def __init__(self,name,age):
        self.name=name
        self.age=age

p1=person("shehnaz",22)
print(p1.name)
print(p1.age)