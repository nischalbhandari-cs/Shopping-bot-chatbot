
import time

#parent class
class Product:
    def __init__(self, name, price):
        self.name=name
        self.price=price

#child class from product 
class Shoe(Product):
    def __init__(self,name, price , size):
        super().__init__(name, price)
        self.size=size
    def __str__(self):
        return f"{self.name}-${self.price}-{self.size}"
    
#child class from product 
class Grocery(Product):
    def __init__(self, name, price, weight): 
        super().__init__(name, price)
        self.weight= weight 

    def __str__(self):
        return f"{self.name}- ${self.price} - {self.weight}lb"

#child class from product 

class Electronic(Product):
    def __init__(self,name, price, brand):
        super().__init__(name, price) 
        self.brand=brand
    
    def __str__(self):
        return f"{self.name}-${self.price}-{self.brand}"


#Shopping cart class 
class ShoppingCart:
    def __init__(self):
        self.items=[]

    def add_item(self,item):
        self.items.append(item) 
        return f"{item.name} Added to cart !!" 
    
    def remove_item(self,item):
        self.items.remove(item) 
        return f"{item.name} removed from the cart !!"  
    
    def show_cart(self):
        print("\n.....Your Cart.........") 
        for item in self.items:
            print(item) 

    def display_total(self):
        total = 0
        for item in self.items:
            total += item.price
            print(f"Adding {item.name}: ${item.price}")
        print(f"Total = ${total:.2f}")  

        #Asking user for the discouunt code 
        discount= input("Bot: Do you have a discount code(yes/no): ") 

        if discount=="yes":
            code= input("Please enter your discount code: ").upper().strip() 
            codes = {
                "SAVE10":10 ,
                "SAVE15" :15,
                "SAVE20": 20,
                "SAVE25" :25, 
            }  
            if code in codes: 
                discount= codes[code] 
                discount_amount= total*(discount/100)  
                total= total-discount_amount 
                print(f"{discount}% applied") 
                print(f"Total: ${total:.2f}") 

            else:
                print("Invalid codes no discount applied") 
                print(f"Total: ${total:,2f}")

        #Asking user for checkout 
        checkout=input("Bot: Would you like a checkout(yes/no)").lower().strip() 

        if checkout=="yes":
            name= input("Bot: Please enter your name: ") 
            number= input("Bot: Please enter your phone number: ")
            address= input("Bot: Please Enter your address: ")  

            print("\n============================")
            print("       ORDER PLACED! 🛒")
            print("============================")
            print(f"Name: {name}")
            print(f"Phone: {number}")
            print (f"Address: {address}")
            print("\nItems:")
            for item in self.items:
                print(f"  - {item}")
            print(f"Total: ${total:.2f}")
            print(f"🌟 {int(total)} points added to your account!")
            print("============================")
            time.sleep(1)
            print("Processing your order... ⏳")
            time.sleep(2)
            print("Packing your items... 📦")
            time.sleep(2)
            print("Out for delivery... 🚚")
            time.sleep(2)
            print("============================")
            print(f"  ORDER DELIVERED! 🎉✅")
            print(f"  Thank you {name}!")
            print("  See you next time! 😊")
            print("============================")


            with open ("order_history.txt", "a") as  file:
                file.write("-------------------------\n") 
                file.write(f"Name: {name}\n") 
                file.write(f"Phone: {number}\n") 
                file.write(f"Address: {address}\n") 
                file.write("\nItems: \n") 
                for item in self.items:
                    file.write(f"{item}\n") 
                file.write(f"Total: ${total:.2f}\n")
                file.write(f"Point {int(total)} has been added \n") 
                file.write("-------------------------\n") 

            print("The reciept have been saved order_history.txt") 

        elif checkout=="no":
            print("Bot: Continue shopping !!") 

# class chatbot 

class Chatbot():
    def __init__(self, cart, products):
        self.cart=cart
        self.products=products

    def respond(self, message):
        message=message.lower().strip() 

        if message== "show cart":
            self.cart.show_cart()

        elif message== "total":
            self.cart.display_total()
            return True

        elif message.startswith("add "): 
            product_name= message[4:] 
            found=False 
            for product in self.products:
                if product.name.lower()==product_name:
                    print(self.cart.add_item(product))
                    found = True
                    break
            if not found:
                    return f"{product_name} is not found !!" 

        elif message.startswith("remove "):
            product_name=message[7:]
            found=False
            for product in self.products:
                if product.name.lower()==product_name:
                    print(self.cart.remove_item(product)) 
                    found=True
                    break 
            if not found:
                    return f"Item cannot be removed its not addded!!" 
            
        elif message == "quit":
            print("Good Bye")
            print("See you next time") 
            return False


        else:
            print("I donot undesrtand you message:") 
            print("Try add/remove/show cart/total\quit")

        return True 
    
#shoe class
nike = Shoe("Nike", 49.99, 26)
adidas = Shoe("Adidas",59.99, 30) 
puma= Shoe("puma", 39.99,35) 
jordan= Shoe("jordan", 99.99, 30)

#grocery class
potato= Grocery("potato", 5.61,5)  
tomato= Grocery("tomato", 4.39, 3)
onion= Grocery("onion",6.99, 10) 
cauliflower= Grocery("Cauliflower", 3.99, 3)

#Electronic class
laptop= Electronic("Laptop", 599, "HP") 
headphone= Electronic("HeadPhone",99.99, "JBL") 
phone= Electronic("Phone", 699, "Samsung") 
earbuds= Electronic("Earbuds", 59.99, "Beats")

products=(nike,adidas, puma, jordan, potato, tomato, onion, cauliflower,
          laptop, headphone, phone, earbuds)

#create cart and chatbot
cart=ShoppingCart() 
bot= Chatbot(cart, products)

#start chatting with chatbot now 
print("Welcome to the shopping cart !")
print("Try using commands: add/remove/show cart/total/quit")  

#keep chatbox running until user quits
while True:
    user_input=input("\n You:").strip()
    if not bot.respond(user_input):
        break
