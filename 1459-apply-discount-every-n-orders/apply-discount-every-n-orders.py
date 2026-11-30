class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount
        self.prices = dict(zip(products, prices))
        self.count = 0

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.count += 1
        subtotal = sum(self.prices[p] * qty for p, qty in zip(product, amount))
        if self.count % self.n == 0:
            return subtotal * ((100 - self.discount) / 100)
        return float(subtotal)


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)