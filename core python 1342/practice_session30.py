#practice session
#coffe shop cup
class coffe_cup():
    def __init__(self,drink_name,size):
        self.name=drink_name
        self.size=size
    def describe(self):
        return self.name,self.size
cup=coffe_cup("Latte","large")
print(cup.describe())   

#library Book
class Book():
    def __init__(self,title,author):
        self.title=title
        self.author=author
        self.is_checked_out=False
    def checkout(self):
        self.is_checked_out=True
    def return_book(self) :
        self.is_checked_out=False
b1=Book("abc","xyz")

print(b1.is_checked_out)
b1.checkout()
print(b1.is_checked_out)
b1.return_book()
print(b1.is_checked_out)


#pet Feeder

class petfeed():
    def __init__(self,pet_name):
        self.pet_name=pet_name
        self.meal_feed=0
    def feed(self):
        self.meal_feed+=1
        return self.meal_feed
pet=petfeed("cat")
print(pet.feed())   

#smart thermostat
class thermostat:
    def __init__(self,room_name,temparature):
      self.room_name=room_name
      self.temparature=temparature
    def raisetemp(self,amount):
        self.temparature+=amount
    def lower_temo(self,amount):
        self.temparature-=amount
t=thermostat("bed room",21)
t.raisetemp(4)
print(t.temparature)  

#shoooping cart
class shooping_cart():
    def __init__(self):
        self.items=[]
    def add_item(self,name):
        self.items.append(name)
    def item_count(self):
        return len(self.items)
cart=shooping_cart()
cart.add_item("apple")
cart.add_item("banana")
print(cart.item_count())


    

        
             

