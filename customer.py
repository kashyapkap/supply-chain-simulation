import random


class Customer:
    """
    Generates random customer demand
    every simulation day.
    """

    def __init__(
        self,
        min_demand=30,
        max_demand=70
    ):

        self.min_demand = min_demand

        self.max_demand = max_demand

    def generate_order(self):

        return random.randint(
            self.min_demand,
            self.max_demand
        )

    def __str__(self):

        return (
            f"Customer("
            f"Demand={self.min_demand}-"
            f"{self.max_demand})"
        )