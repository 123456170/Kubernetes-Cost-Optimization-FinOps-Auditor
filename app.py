import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="K8s FinOps Optimizer", layout="wide")
st.title("☁️ Kubernetes Cost Optimization & FinOps Auditor")
st.markdown("**Interactive Demo** — Analyze, attribute, and optimize your Kubernetes spend")

# Sidebar
st.sidebar.header("Cluster Configuration")
cluster_name = st.sidebar.text_input("Cluster Name", "prod-us-west-2")
total_monthly_cost = st.sidebar.number_input("Total Monthly Cost ($)", value=12450)
num_namespaces = st.sidebar.slider("Number of Namespaces", 5, 25, 12)

# Sample Data
namespaces = ["frontend", "backend", "payment", "analytics", "auth", "monitoring"]
teams = ["Consumer", "Payments", "Data", "Platform"]

# Tabs
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "Cluster Inventory", 
    "Cost Attribution", 
    "Efficiency & Rightsizing", 
    "Anomalies & Roadmap", 
    "Chargeback & Reports"
])

with tab1:
    st.header("STEP 1 — Cluster Cost Inventory")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total Monthly Cost", f"${total_monthly_cost:,}", "↓12%")
    with col2:
        st.metric("Avg CPU Utilization", "42%", "Low")
    with col3:
        st.metric("Idle Capacity Waste", "$3,850", "31%")
    
    st.subheader("Node Pool Breakdown")
    node_data = pd.DataFrame({
        "Node Type": ["m5.large", "m5.xlarge", "t3.medium"],
        "Count": [8, 4, 6],
        "Monthly Cost": [1850, 3200, 980]
    })
    st.dataframe(node_data, use_container_width=True)

with tab2:
    st.header("STEP 2/3 — Namespace & Team Attribution")
    df = pd.DataFrame({
        "Namespace": namespaces,
        "Team": np.random.choice(teams, len(namespaces)),
        "Monthly Cost": np.random.randint(400, 2800, len(namespaces)),
        "CPU Share %": np.random.randint(5, 35, len(namespaces)),
        "Memory Share %": np.random.randint(8, 40, len(namespaces))
    })
    df = df.sort_values("Monthly Cost", ascending=False)
    st.dataframe(df, use_container_width=True)
    
    st.subheader("Cost by Team (Roll-up)")
    team_cost = df.groupby("Team")["Monthly Cost"].sum().reset_index()
    st.bar_chart(team_cost.set_index("Team"))

with tab3:
    st.header("STEP 4/6 — Resource Efficiency & Rightsizing")
    st.subheader("Top Over-Provisioned Workloads")
    rightsizing = pd.DataFrame({
        "Workload": ["frontend-deploy", "payment-service", "analytics-worker"],
        "Namespace": ["frontend", "payment", "analytics"],
        "Efficiency": ["18%", "24%", "35%"],
        "Current CPU Req": ["2000m", "1500m", "4000m"],
        "P95 Usage": ["320m", "280m", "650m"],
        "Recommended": ["600m", "500m", "1200m"],
        "Est. Monthly Savings": ["$620", "$450", "$890"]
    })
    st.dataframe(rightsizing, use_container_width=True)
    st.success(f"**Total Rightsizing Opportunity: ${rightsizing['Est. Monthly Savings'].str.replace('$','').astype(int).sum():,}**")

with tab4:
    st.header("STEP 5/8 — Anomalies & Optimization Roadmap")
    st.info("🚨 **Anomaly Detected**: Payment namespace +48% WoW (new checkout service)")
    
    st.subheader("Platform Optimization Recommendations")
    roadmap = [
        "→ Rightsize node pools (est. $1,800/mo)",
        "→ Enable Spot instances for non-critical workloads",
        "→ Enforce ResourceQuotas on all namespaces",
        "→ Tune Cluster Autoscaler"
    ]
    for item in roadmap:
        st.write(item)

with tab5:
    st.header("STEP 7 — Chargeback Reports")
    st.download_button(
        "📥 Download Finance CSV",
        data="team,namespace,cost\nConsumer,frontend,2450\n...",
        file_name="k8s_chargeback.csv",
        mime="text/csv"
    )
    st.success("Executive Summary PDF ready (demo)")

st.caption("Kubernetes FinOps Demo • Built with Streamlit • No real data connected")