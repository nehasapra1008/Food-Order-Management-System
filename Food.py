class Food:
    def __init__(self,id,name,price):
        self.id=id
        self.name=name
        self.price =price

    def display(self):
        print("Id=", self.id, "Name=", self.name, "Price=", self.price)