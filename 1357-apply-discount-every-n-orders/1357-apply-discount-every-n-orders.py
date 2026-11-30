class Cashier(object):

    def __init__(self, n, discount, products, prices):
        """
        :type n: int
        :type discount: int
        :type products: List[int]
        :type prices: List[int]
        """
        self.n = n
        self.discount_factor = (100 - discount) / 100.0
        self.customer_count = 0
        self.price_map = {prod: price for prod, price in zip(products, prices)}

    def getBill(self, product, amount):
        """
        :type product: List[int]
        :type amount: List[int]
        :rtype: float
        """
        self.customer_count += 1
        subtotal = 0

        for prod_id, qty in zip(product, amount):
            subtotal += self.price_map[prod_id] * qty

        if self.customer_count % self.n == 0:
            return subtotal * self.discount_factor

        return float(subtotal)

# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)