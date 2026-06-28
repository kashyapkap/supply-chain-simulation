class Warehouse:
    """
    Stores finished goods and fulfills
    customer orders.
    """

    def __init__(self, inventory, reorder_point):

        self.inventory = inventory

        self.reorder_point = reorder_point

    def receive_goods(self, quantity):

        self.inventory += quantity

    def fulfill_order(self, demand):

        shipped = min(
            demand,
            self.inventory
        )

        self.inventory -= shipped

        return shipped

    def needs_restock(self):

        return self.inventory <= self.reorder_point

    def __str__(self):

        return (
            f"Warehouse("
            f"Inventory={self.inventory})"
        )