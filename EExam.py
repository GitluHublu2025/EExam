import pandas as pd
import streamlit as st

# Title
st.title("Engineering College Admissions (2025–26)")

# Data
data = [
    ["IIT", "JEE Main → JEE Advanced", "Nov 2025", "Jan & Apr 2026; Adv: May/Jun 2026", "Jun 2026", "Jul 2026", "UG: ₹2–3L/year"],
    ["IISc", "JEE Main/Adv (UG), JAM/GATE (PG)", "May 2025", "Feb–May 2025", "May 2025", "Jun 2025", "UG: ₹30–40k; PG: ₹2–3L"],
    ["IIIT (Central)", "JEE Main", "Nov 2025", "Jan & Apr 2026", "Jun 2026", "Jul 2026", "UG: ₹1.5–3L/year"],
    ["NIT", "JEE Main", "Nov 2025", "Jan & Apr 2026", "Jun 2026", "Jul 2026", "UG: ₹1.5–2L/year"],
    ["BITS Pilani", "BITSAT", "Feb 2026", "Apr 2026", "May 2026", "Jun 2026", "UG: ₹1.8–2L/year"],
    ["Manipal", "MET", "Dec 2025", "Dec 2025 – Jan 2026", "Jan 2026", "Feb 2026", "UG: ₹2–3L/year"],
    ["VIT", "VITEEE", "Jan 2026", "Apr 2026", "Apr 2026", "May 2026", "UG: ₹1.8–2.5L/year"],
    ["SRM", "SRMJEEE", "Oct 2025", "Apr 2026", "Apr 2026", "May 2026", "UG: ₹1.8–2.5L/year"],
    ["SNU", "SNUSAT + Interview", "Nov 2024", "Jan – Feb 2025", "Mar 2025", "Apr 2025", "UG: ₹3–4L/year"],
    ["SSN", "TNEA (UG), TANCET/GATE (PG)", "Mar 2025", "Feb–May 2025", "Jun 2025", "Jul 2025", "UG: ₹57K–1.8L/year"],
    ["SVCE", "TNEA (UG), TANCET/GATE (PG)", "Mar 2025", "Feb–May 2025", "Jun 2025", "Jul 2025", "UG: ₹57K–1.5L/year"],
    ["IIIT-D", "JEE Main + CSAT", "Nov 2025", "Jan/Apr 2026 + Jun 2026", "Jul 2026", "Aug 2026", "UG: ₹1.8–2L/year"],
    ["Govt Colleges (South India)", "TNEA/KCET/KEAM", "Mar 2025", "Apr–May 2025", "Jun 2025", "Jul–Aug 2025", "UG: ₹30K–2.5L"]
]

columns = [
    "Institution", "Admission Test(s)", "Application Opens",
    "Entrance Exam Dates", "Admission Open", "Admission Close",
    "Tentative Cost (1st Year)"
]

df = pd.DataFrame(data, columns=columns)

# Sidebar filter
with st.sidebar:
    st.header("🔍 Filter Options")
    institute = st.multiselect("Select Institutions", options=df["Institution"].unique())
    cost_filter = st.selectbox("Cost Filter", ["All", "Below ₹1L", "₹1L–₹2L", "Above ₹2L"])

# Filter logic
filtered_df = df.copy()

if institute:
    filtered_df = filtered_df[filtered_df["Institution"].isin(institute)]

if cost_filter != "All":
    if cost_filter == "Below ₹1L":
        filtered_df = filtered_df[filtered_df["Tentative Cost (1st Year)"].str.contains("₹30K|₹57K|₹40k|₹30–40k")]
    elif cost_filter == "₹1L–₹2L":
        filtered_df = filtered_df[filtered_df["Tentative Cost (1st Year)"].str.contains("₹1.5|₹1.8|₹2L|₹57K–1.8L|₹1.5L")]
    elif cost_filter == "Above ₹2L":
        filtered_df = filtered_df[filtered_df["Tentative Cost (1st Year)"].str.contains("₹3|₹2–3L|₹3–4L")]

# Table with sorting
st.dataframe(filtered_df, use_container_width=True)
