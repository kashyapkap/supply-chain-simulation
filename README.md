# 📦 Supply Chain Digital Twin & Inventory Optimization System

A Python-based end-to-end **Supply Chain Digital Twin** that simulates supplier procurement, manufacturing, warehouse inventory management, and customer demand over a 30-day period. The project generates operational KPIs, exports simulation reports, and provides an interactive Streamlit dashboard for visualization.

---

## 🚀 Project Overview

This project models a real-world supply chain where:

- Customers generate daily product demand.
- The warehouse fulfills customer orders.
- Inventory levels are continuously monitored.
- Manufacturing is triggered automatically when inventory reaches the reorder point.
- Suppliers replenish raw materials with configurable lead times.
- Key operational KPIs are calculated and visualized.

The goal is to demonstrate how inventory policies and production planning affect supply chain performance.

---

## 🏗️ System Architecture

```
                   Customer
                       │
              Daily Product Demand
                       │
                       ▼
                Warehouse Inventory
                       │
        Inventory ≤ Reorder Point
                       │
                       ▼
                 Manufacturer
                       │
          Raw Material Requirement
                       │
                       ▼
                  Supplier
              (Lead Time Simulation)
```

---

## ✨ Features

- ✅ End-to-End Supply Chain Simulation
- ✅ Object-Oriented Design (Python)
- ✅ Supplier Lead Time Simulation
- ✅ Manufacturing Capacity Constraints
- ✅ Warehouse Inventory Management
- ✅ Automatic Reorder Logic
- ✅ Random Customer Demand Generation
- ✅ Stockout Detection
- ✅ Fill Rate & Service Level Calculation
- ✅ CSV Report Generation
- ✅ Interactive Streamlit Dashboard
- ✅ Plotly Visualizations

---

## 📊 Dashboard

The Streamlit dashboard provides:

- 📦 Customer Demand KPI
- 🚚 Orders Shipped KPI
- ✅ Fill Rate
- 🏬 Ending Inventory
- ⚠️ Stockout Days
- 🏭 Total Production
- 📈 Warehouse Inventory Trend
- 📊 Daily Customer Demand
- 🏭 Daily Production Output
- 🚛 Supplier Deliveries
- 📋 Simulation Report Table
- 📥 Downloadable CSV Report

---

## 📈 Key Performance Indicators

The simulation automatically calculates:

- Fill Rate (%)
- Service Level (%)
- Total Customer Demand
- Total Orders Fulfilled
- Stockout Days
- Total Production
- Average Inventory
- Ending Inventory
- Supplier Material Ordered

---

## 📁 Project Structure

```
Supply-Chain-Simulation/
│
├── dashboard/
│   └── app.py
│
├── reports/
│   └── simulation_report.csv
│
├── config.py
├── customer.py
├── supplier.py
├── manufacturer.py
├── warehouse.py
├── simulation.py
├── main.py
│
├── requirements.txt
└── README.md
```

---

## ⚙️ Technologies Used

- Python 3.14
- Pandas
- Streamlit
- Plotly
- Object-Oriented Programming (OOP)

---

## ▶️ Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/Supply-Chain-Simulation.git
```

Move into the project folder:

```bash
cd Supply-Chain-Simulation
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Simulation

Generate the simulation report:

```bash
python main.py
```

This creates:

```
reports/simulation_report.csv
```

---

## 📊 Launch the Dashboard

```bash
streamlit run dashboard/app.py
```

---

## 📄 Output

The project generates:

- 30-day operational simulation
- Daily inventory records
- Customer demand history
- Production schedule
- Supplier deliveries
- CSV performance report
- Interactive dashboard

---

## 📷 Dashboard Preview

> Add one or two screenshots of your Streamlit dashboard here after uploading them to GitHub.

Example:

```
images/dashboard.png
```

---

## 🎯 Learning Outcomes

Through this project, I gained practical experience in:

- Supply Chain Simulation
- Inventory Control
- Warehouse Operations
- Production Planning
- Procurement Management
- Object-Oriented Python Development
- Data Visualization
- KPI Design
- Dashboard Development

---

## 🔮 Future Improvements

- Multi-product simulation
- Multiple warehouses
- Multiple suppliers
- Transportation cost optimization
- Demand forecasting
- EOQ optimization
- Safety stock optimization
- Scenario comparison dashboard

---

## 👨‍💻 Author

**Sai Kashyap Phanimukla**

Industrial & Systems Engineering  
Indian Institute of Technology Kharagpur

---

## ⭐ If you found this project useful, consider giving it a star!