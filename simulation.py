import os
import random
import pandas as pd

from supplier import Supplier
from manufacturer import Manufacturer
from warehouse import Warehouse
from customer import Customer

from config import (
    SIMULATION_DAYS,
    SUPPLIER_RAW_MATERIAL,
    SUPPLIER_LEAD_TIME,
    MANUFACTURER_RAW_MATERIAL,
    PRODUCTION_CAPACITY,
    WAREHOUSE_INITIAL_STOCK,
    REORDER_POINT,
    REORDER_QUANTITY,
)


class SupplyChainSimulation:

    def __init__(self):

        self.supplier = Supplier(
            raw_material=SUPPLIER_RAW_MATERIAL,
            lead_time=SUPPLIER_LEAD_TIME
        )

        self.manufacturer = Manufacturer(
            raw_material=MANUFACTURER_RAW_MATERIAL,
            production_capacity=PRODUCTION_CAPACITY
        )

        self.warehouse = Warehouse(
            inventory=WAREHOUSE_INITIAL_STOCK,
            reorder_point=REORDER_POINT
        )

        self.customer = Customer()

        # -----------------------
        # KPIs
        # -----------------------

        self.total_demand = 0
        self.total_shipped = 0
        self.total_produced = 0
        self.total_supplier_delivery = 0

        self.stockout_days = 0

        # Daily report

        self.daily_report = []

        # Lead time queue

        self.incoming_raw_material = []

    # ==========================================
    # Receive supplier deliveries
    # ==========================================

    def receive_supplier_orders(self, current_day):

        delivered_today = 0

        remaining_orders = []

        for delivery_day, quantity in self.incoming_raw_material:

            if delivery_day == current_day:

                self.manufacturer.receive_raw_material(quantity)

                delivered_today += quantity

            else:

                remaining_orders.append((delivery_day, quantity))

        self.incoming_raw_material = remaining_orders

        return delivered_today

    # ==========================================
    # Place supplier order
    # ==========================================

    def place_supplier_order(self, current_day, quantity):

        supplied = self.supplier.supply(quantity)

        arrival_day = current_day + self.supplier.lead_time

        self.incoming_raw_material.append(
            (arrival_day, supplied)
        )

        return supplied

    # ==========================================
    # Main Simulation
    # ==========================================

    def run(self):

        print("=" * 70)
        print("SUPPLY CHAIN DIGITAL TWIN SIMULATION")
        print("=" * 70)

        for day in range(1, SIMULATION_DAYS + 1):

            print(f"\nDAY {day}")
            print("-" * 70)

            supplier_delivery_today = self.receive_supplier_orders(day)

            # -----------------------------
            # Customer Demand
            # -----------------------------

            demand = self.customer.generate_order()

            shipped = self.warehouse.fulfill_order(demand)

            if shipped < demand:
                stockout = True
                self.stockout_days += 1
            else:
                stockout = False

            self.total_demand += demand
            self.total_shipped += shipped

            # -----------------------------
            # Production
            # -----------------------------

            produced_today = 0

            if self.warehouse.needs_restock():

                produced_today = self.manufacturer.produce()

                self.total_produced += produced_today

                self.warehouse.receive_goods(produced_today)

                self.manufacturer.finished_goods = 0

                if self.manufacturer.raw_material < PRODUCTION_CAPACITY:

                    ordered = self.place_supplier_order(
                        day,
                        REORDER_QUANTITY
                    )

                    self.total_supplier_delivery += ordered

            # -----------------------------
            # Console Output
            # -----------------------------

            print(f"Demand                : {demand}")
            print(f"Shipped               : {shipped}")
            print(f"Warehouse Inventory   : {self.warehouse.inventory}")
            print(f"Manufacturer RM       : {self.manufacturer.raw_material}")
            print(f"Produced Today        : {produced_today}")
            print(f"Supplier Delivery     : {supplier_delivery_today}")
            print(f"Stockout              : {'YES' if stockout else 'NO'}")

            self.daily_report.append({

                "Day": day,

                "Customer Demand": demand,

                "Units Shipped": shipped,

                "Warehouse Inventory": self.warehouse.inventory,

                "Manufacturer Raw Material":
                    self.manufacturer.raw_material,

                "Produced Today": produced_today,

                "Supplier Delivery": supplier_delivery_today,

                "Stockout": stockout

            })
                    # ==========================================
        # Simulation Completed
        # ==========================================

        self.generate_summary()

    # ==========================================
    # KPI Summary
    # ==========================================

    def generate_summary(self):

        print("\n")
        print("=" * 70)
        print("SIMULATION SUMMARY")
        print("=" * 70)

        fill_rate = (
            (self.total_shipped / self.total_demand) * 100
            if self.total_demand > 0
            else 0
        )

        service_level = (
            ((SIMULATION_DAYS - self.stockout_days) / SIMULATION_DAYS) * 100
        )

        production_utilization = (
            (
                self.total_produced
                /
                (PRODUCTION_CAPACITY * SIMULATION_DAYS)
            ) * 100
        )

        average_inventory = (
            sum(
                row["Warehouse Inventory"]
                for row in self.daily_report
            )
            / len(self.daily_report)
        )

        print(f"Simulation Days           : {SIMULATION_DAYS}")
        print(f"Total Customer Demand     : {self.total_demand}")
        print(f"Total Orders Fulfilled    : {self.total_shipped}")
        print(f"Fill Rate                 : {fill_rate:.2f}%")
        print(f"Service Level             : {service_level:.2f}%")
        print(f"Stockout Days             : {self.stockout_days}")
        print(f"Total Production          : {self.total_produced}")
        print(f"Supplier Material Ordered : {self.total_supplier_delivery}")
        print(f"Average Inventory         : {average_inventory:.2f}")
        print(f"Ending Inventory          : {self.warehouse.inventory}")

        self.export_report()

    # ==========================================
    # Export CSV Report
    # ==========================================

    def export_report(self):

        os.makedirs("reports", exist_ok=True)

        report = pd.DataFrame(self.daily_report)

        report.to_csv(
            "reports/simulation_report.csv",
            index=False
        )

        print("\nCSV Report Generated Successfully.")
        print("Location : reports/simulation_report.csv")

        print("=" * 70)
        print("SIMULATION FINISHED")
        print("=" * 70)