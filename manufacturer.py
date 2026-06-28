class Manufacturer:
    def __init__(self, raw_material, production_capacity):
        self.raw_material = raw_material
        self.production_capacity = production_capacity
        self.finished_goods = 0

    def produce(self):
        # Determine how many units can be produced
        units_to_produce = min(self.raw_material, self.production_capacity)

        # Consume raw material
        self.raw_material -= units_to_produce

        # Increase finished goods
        self.finished_goods += units_to_produce

        return units_to_produce

    def receive_raw_material(self, quantity):
        self.raw_material += quantity