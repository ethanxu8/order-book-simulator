class Order: 
    def __init__(self,order_id, side, price, quantity, timestamps):
        self.order_id = order_id #unique id 
        self.side = side #buy or sell
        self.price = price #price of the order
        self.quantity = quantity #quantity of the order
        self.timestamps = timestamps #timestamp of the order