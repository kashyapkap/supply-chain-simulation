import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(
    page_title="Supply Chain Digital Twin",
    page_icon="📦",
    layout="wide"
)

# -----------------------------
# Custom CSS
# -----------------------------
st.markdown("""
<style>
.main-title {
    font-size: 44px;
    font-weight: 800;
    margin-bottom: 5px;
}
.subtitle {
    font-size: 18px;
    color: #A0AEC0;
    margin-bottom: 30px;
}
.kpi-card {
    background-color: #111827;
    border: 1px solid #2D3748;
    border-radius: 16px;
    padding: 22px;
    box-shadow: 0px 4px 14px rgba(0,0,0,0.25);
}
.kpi-label {
    font-size: 14px;
    color: #A0AEC0;
    text-transform: uppercase;
    letter-spacing: 0.08em;
}
.kpi-value {
    font-size: 34px;
    font-weight: 800;
    color: white;
}
.section-title {
    font-size: 26px;
    font-weight: 700;
    margin-top: 25px;
    margin-bottom: 15px;
}
</style>
""", unsafe_allow_html=True)

# -----------------------------
# Load Data
# -----------------------------
REPORT_PATH = Path(__file__).parent.parent / "reports" / "simulation_report.csv"

if not REPORT_PATH.exists():
    st.error("Simulation report not found. Run `python main.py` first.")
    st.stop()

df = pd.read_csv(REPORT_PATH)

# -----------------------------
# KPIs
# -----------------------------
total_demand = int(df["Customer Demand"].sum())
total_shipped = int(df["Units Shipped"].sum())
fill_rate = (total_shipped / total_demand) * 100 if total_demand else 0
stockout_days = int(df["Stockout"].sum())
ending_inventory = int(df["Warehouse Inventory"].iloc[-1])
total_production = int(df["Produced Today"].sum())
avg_inventory = round(df["Warehouse Inventory"].mean(), 2)
service_level = ((len(df) - stockout_days) / len(df)) * 100

# -----------------------------
# Sidebar
# -----------------------------
st.sidebar.title("📌 Project Summary")
st.sidebar.markdown("""
**Supply Chain Digital Twin**

A 30-day simulation of an end-to-end supply chain covering:

- Supplier procurement  
- Manufacturing  
- Warehouse inventory  
- Customer demand  
- Reorder logic  
- KPI reporting  
""")

st.sidebar.divider()
st.sidebar.metric("Average Inventory", avg_inventory)
st.sidebar.metric("Fill Rate", f"{fill_rate:.2f}%")
st.sidebar.metric("Service Level", f"{service_level:.2f}%")
st.sidebar.metric("Stockout Days", stockout_days)

# -----------------------------
# Header
# -----------------------------
st.markdown('<div class="main-title">📦 Supply Chain Digital Twin Dashboard</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Operations, Inventory, Production and Fulfillment Monitoring</div>', unsafe_allow_html=True)

# -----------------------------
# KPI Cards
# -----------------------------
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">📦 Customer Demand</div>
        <div class="kpi-value">{total_demand}</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">🚚 Orders Shipped</div>
        <div class="kpi-value">{total_shipped}</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">✅ Fill Rate</div>
        <div class="kpi-value">{fill_rate:.2f}%</div>
    </div>
    """, unsafe_allow_html=True)

st.write("")

col4, col5, col6 = st.columns(3)

with col4:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">🏬 Ending Inventory</div>
        <div class="kpi-value">{ending_inventory}</div>
    </div>
    """, unsafe_allow_html=True)

with col5:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">⚠️ Stockout Days</div>
        <div class="kpi-value">{stockout_days}</div>
    </div>
    """, unsafe_allow_html=True)

with col6:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">🏭 Total Production</div>
        <div class="kpi-value">{total_production}</div>
    </div>
    """, unsafe_allow_html=True)

st.divider()

# -----------------------------
# Charts
# -----------------------------
st.markdown('<div class="section-title">📈 Inventory Performance</div>', unsafe_allow_html=True)

fig_inventory = px.line(
    df,
    x="Day",
    y="Warehouse Inventory",
    markers=True,
    title="Warehouse Inventory Over 30 Days"
)
fig_inventory.update_layout(
    hovermode="x unified",
    title_x=0.02,
    margin=dict(l=20, r=20, t=60, b=20)
)
st.plotly_chart(fig_inventory, use_container_width=True)

col_a, col_b = st.columns(2)

with col_a:
    fig_demand = px.bar(
        df,
        x="Day",
        y="Customer Demand",
        title="Daily Customer Demand"
    )
    fig_demand.update_layout(title_x=0.02, margin=dict(l=20, r=20, t=60, b=20))
    st.plotly_chart(fig_demand, use_container_width=True)

with col_b:
    fig_production = px.bar(
        df,
        x="Day",
        y="Produced Today",
        title="Daily Production Output"
    )
    fig_production.update_layout(title_x=0.02, margin=dict(l=20, r=20, t=60, b=20))
    st.plotly_chart(fig_production, use_container_width=True)

col_c, col_d = st.columns(2)

with col_c:
    fig_supplier = px.bar(
        df,
        x="Day",
        y="Supplier Delivery",
        title="Supplier Deliveries"
    )
    fig_supplier.update_layout(title_x=0.02, margin=dict(l=20, r=20, t=60, b=20))
    st.plotly_chart(fig_supplier, use_container_width=True)

with col_d:
    fig_stockout = px.bar(
        df,
        x="Day",
        y="Stockout",
        title="Stockout Occurrence"
    )
    fig_stockout.update_layout(title_x=0.02, margin=dict(l=20, r=20, t=60, b=20))
    st.plotly_chart(fig_stockout, use_container_width=True)

# -----------------------------
# Report Table
# -----------------------------
st.markdown('<div class="section-title">📋 Simulation Report</div>', unsafe_allow_html=True)

st.dataframe(
    df,
    use_container_width=True,
    hide_index=True
)

csv = df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="📥 Download Simulation Report",
    data=csv,
    file_name="simulation_report.csv",
    mime="text/csv"
)

st.divider()
st.caption("Supply Chain Digital Twin & Inventory Optimization System | Built with Python, Pandas, Plotly and Streamlit")