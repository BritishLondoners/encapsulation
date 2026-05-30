class Computer:
    def __init__(self):
        self.maxprice = 900

    def sell(self):
        print("Selling Price: {}".format(self.maxprice))

    def setMaxPrice(self, price):
        self.maxprice = price


if __name__ == "__main__":
    c = Computer()
    c.sell()

    # Change the price directly
    c.maxprice = 1000
    c.sell()

    # Using setter function
    c.setMaxPrice(800)
    c.sell()