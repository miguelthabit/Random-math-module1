print("*************")
print("*******encapsulation****")
class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age

    def get_age(self):
        return self.__age
    def set_age(self,newage):
        if newage >0:
            self.__age =newage
        else:
            print("Age cannot be les than 0 ")
P1=Person("Spydersammy",2)
print(P1.name)
print(P1.age)

               
      




