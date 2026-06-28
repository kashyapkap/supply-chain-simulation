class Supplier:
    """
    Supplier maintains raw material inventory
    and fulfills manufacturer purchase orders.
    """

    def __init__(self, raw_material, lead_time):
        self.raw_material = raw_material
        self.lead_time = lead_time

    def supply(self, quantity):
        """
        Supplies raw material to manufacturer.
        Returns actual quantity supplied.
        """

        supplied = min(quantity, self.raw_material)

        self.raw_material -= supplied

        return supplied

    def __str__(self):
        return (
            f"Supplier("
            f"Raw Material={self.raw_material}, "
            f"Lead Time={self.lead_time})"
        )