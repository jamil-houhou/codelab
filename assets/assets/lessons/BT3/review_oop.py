class Product:
    def __init__(self, name, price, qty):
        self.name, self.price, self.qty = name, price, qty

    def __repr__(self):
        return f"{self.name}(${self.price}, x{self.qty})"

stock = [Product("Pen", 1.5, 120), Product("Bag", 25, 8), Product("Book", 12, 40)]

stock.sort(key=lambda p: p.price)                   # sorting
print("By price:", stock)

value = sum(p.price * p.qty for p in stock)         # data processing
print("Stock value:", value)

low = [p.name for p in stock if p.qty < 10]         # filtering
print("Low stock:", low)
