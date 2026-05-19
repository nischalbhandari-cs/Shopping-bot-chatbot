# 🛒 Shopping Bot Chatbot (OOP-Based Shopping System)

Welcome to my Shopping Bot Chatbot project! This Python application simulates a real online shopping experience through a chatbot interface built using core Object-Oriented Programming concepts.

## 🎓 Learning Journey

As an aspiring AI Software Engineer, I built this project to gain hands-on experience with:

- Object-Oriented Programming (OOP)
- Class inheritance and structure
- File handling in Python
- Building chatbot logic

## 🚀 Features

- Chatbot interface controlled by typed commands
- Multiple product categories (Shoes, Groceries, Electronics)
- Add and remove items from cart
- Discount codes at checkout
- Delivery simulation
- Automatic receipt saving to order_history.txt

## ⚙️ How to Run

```
python shopping_bot.py
```

## 💬 Commands

| Command | Description |
|---------|-------------|
| `add [product]` | Add item to cart |
| `remove [product]` | Remove item from cart |
| `show cart` | Display cart items |
| `total` | Show total and checkout |
| `quit` | Exit program |

## 🏷️ Discount Codes

| Code | Discount |
|------|----------|
| SAVE10 | 10% off |
| SAVE15 | 15% off |
| SAVE20 | 20% off |
| SAVE25 | 25% off |

## 🧠 Code Breakdown

**Product Class**
Parent class that holds name and price for all products.

**Shoe Class**
Child class of Product. Adds size attribute for shoes.

**Grocery Class**
Child class of Product. Adds weight attribute for groceries.

**Electronic Class**
Child class of Product. Adds brand attribute for electronics.

**ShoppingCart Class**
Handles adding, removing, displaying items and calculating total.

**Chatbot Class**
Processes user commands and connects all classes together.

**File Handling**
Saves order receipts automatically to order_history.txt.

## 🔮 Future Improvements

- Add GUI interface
- Build web version using Flask
- Add user login and account system
- Support multiple quantities of same item
- Connect to real payment system

## ⚠️ Note

This project was built for learning purposes.
Some parts of development were assisted using AI tools.

## 👨‍💻 Created By

Nischal Bhandari
GitHub: github.com/nischalbhandari-cs
