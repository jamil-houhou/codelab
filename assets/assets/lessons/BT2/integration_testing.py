import unittest

class Cart:
    def __init__(self):
        self.items = []
    def add(self, name, price, qty=1):
        self.items.append((name, price, qty))
    def total(self):
        return sum(price * qty for _, price, qty in self.items)

def apply_discount(amount, percent):
    return round(amount * (100 - percent) / 100, 2)

class TestCheckout(unittest.TestCase):
    # Integration test: Cart and apply_discount working together
    def test_checkout(self):
        cart = Cart()
        cart.add("Book", 20, 2)
        cart.add("Pen", 1.5, 4)
        self.assertEqual(apply_discount(cart.total(), 10), 41.4)

unittest.main(argv=["ci"], exit=False, verbosity=2)

# In a team, CI (Continuous Integration) runs these tests
# automatically on every change (for example with GitHub Actions).
