import io
import sqlite3
from datetime import datetime

import pandas as pd
import plotly.express as px
import streamlit as st


st.set_page_config(page_title="Business Process and Operations Analysis Dashboard", layout="wide")


@st.cache_data
def load_data(path: str) -> pd.DataFrame:
    df = pd.read_csv(path)
    df["Assigned Date"] = pd.to_datetime(df["Assigned Date"], errors="coerce")
    df["Completion Date"] = pd.to_datetime(df["Completion Date"], errors="coerce")
    return df


@st.cache_resource
def create_sqlite_connection(df: pd.DataFrame):
    conn = sqlite3.connect(":memory:", check_same_thread=False)
    df.to_sql("operations", conn, if_exists="replace", index=False)
    return conn


def run_query(conn, query: str) -> pd.DataFrame:
    return pd.read_sql_query(query, conn)


def kpi_card(label: str, value: str, help_text: str = ""):
    st.metric(label=label, value=value, help=help_text)


def to_excel_bytes(df: pd.DataFrame) -> bytes:
    buffer = io.BytesIO()
    with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
        df.to_excel(writer, index=False, sheet_name="Filtered_Report")
    buffer.seek(0)
    return buffer.read()


st.title("Business Process and Operations Analysis Dashboard")
st.caption("Beginner-to-intermediate Business Analyst portfolio project with Python, SQL, Excel, and Streamlit")

# Load pre-cleaned data.
df = load_data("dataset/business_operations_cleaned.csv")

# Sidebar filters.
st.sidebar.header("Filters")
department_options = sorted(df["Department"].dropna().unique())
region_options = sorted(df["Client Region"].dropna().unique())
status_options = sorted(df["Task Status"].dropna().unique())

selected_departments = st.sidebar.multiselect("Department", department_options, default=department_options)
selected_regions = st.sidebar.multiselect("Client Region", region_options, default=region_options)
selected_status = st.sidebar.multiselect("Task Status", status_options, default=status_options)
search_employee = st.sidebar.text_input("Search Employee ID", "")

filtered_df = df[
    (df["Department"].isin(selected_departments))
    & (df["Client Region"].isin(selected_regions))
    & (df["Task Status"].isin(selected_status))
].copy()

if search_employee.strip():
    filtered_df = filtered_df[
        filtered_df["Employee ID"].str.contains(search_employee.strip(), case=False, na=False)
    ]

conn = create_sqlite_connection(filtered_df)

# KPI calculations.
total_tasks = len(filtered_df)
completed_tasks = int((filtered_df["Task Status"] == "Completed").sum())
delayed_tasks = int((filtered_df["Delay Status"] == "Delayed").sum())

avg_completion_time = filtered_df["Task Completion Days"].dropna().mean()
cost_utilization = (filtered_df["Budget Used"].sum() / filtered_df["Budget Allocated"].sum() * 100) if total_tasks else 0
productivity_rate = (completed_tasks / total_tasks * 100) if total_tasks else 0
operational_efficiency = (filtered_df["Revenue Generated"].sum() / filtered_df["Operational Cost"].sum()) if total_tasks else 0

monthly = (
    filtered_df.groupby("Month", as_index=False)["Revenue Generated"].sum().sort_values("Month")
)
revenue_growth = 0
if len(monthly) >= 2 and monthly.iloc[-2]["Revenue Generated"] != 0:
    revenue_growth = ((monthly.iloc[-1]["Revenue Generated"] - monthly.iloc[-2]["Revenue Generated"]) / monthly.iloc[-2]["Revenue Generated"]) * 100

kpi_col1, kpi_col2, kpi_col3, kpi_col4, kpi_col5 = st.columns(5)
with kpi_col1:
    kpi_card("Operational Efficiency", f"{operational_efficiency:.2f}")
with kpi_col2:
    kpi_card("Avg Completion Time (Days)", f"{avg_completion_time:.2f}" if pd.notna(avg_completion_time) else "N/A")
with kpi_col3:
    kpi_card("Cost Utilization", f"{cost_utilization:.2f}%")
with kpi_col4:
    kpi_card("Revenue Growth (MoM)", f"{revenue_growth:.2f}%")
with kpi_col5:
    kpi_card("Productivity Rate", f"{productivity_rate:.2f}%")

st.markdown("---")

# SQL powered analyses.
st.subheader("Operational Performance Metrics")

dept_query = """
SELECT
    Department,
    COUNT(*) AS total_tasks,
    SUM(CASE WHEN [Task Status] = 'Completed' THEN 1 ELSE 0 END) AS completed_tasks,
    ROUND(AVG([Team Performance Score]), 2) AS avg_team_score,
    ROUND(AVG([Customer Satisfaction Score]), 2) AS avg_csat
FROM operations
GROUP BY Department
ORDER BY total_tasks DESC;
"""
dept_perf = run_query(conn, dept_query)

proj_query = """
SELECT
    [Project Name],
    COUNT(*) AS total_tasks,
    ROUND(SUM([Revenue Generated]), 2) AS total_revenue,
    ROUND(SUM([Operational Cost]), 2) AS total_cost,
    ROUND(AVG([Task Completion Days]), 2) AS avg_completion_days
FROM operations
GROUP BY [Project Name]
ORDER BY total_revenue DESC;
"""
project_perf = run_query(conn, proj_query)

delay_query = """
SELECT
    Department,
    COUNT(*) AS delayed_tasks
FROM operations
WHERE [Delay Status] = 'Delayed'
GROUP BY Department
ORDER BY delayed_tasks DESC;
"""
delay_perf = run_query(conn, delay_query)

prod_query = """
SELECT
    [Employee ID],
    COUNT(*) AS total_tasks,
    SUM(CASE WHEN [Task Status] = 'Completed' THEN 1 ELSE 0 END) AS completed_tasks,
    ROUND(AVG([Hours Worked]), 2) AS avg_hours,
    ROUND(SUM([Revenue Generated]), 2) AS revenue_generated
FROM operations
GROUP BY [Employee ID]
ORDER BY completed_tasks DESC, revenue_generated DESC
LIMIT 15;
"""
employee_prod = run_query(conn, prod_query)

col_a, col_b = st.columns(2)
with col_a:
    st.dataframe(dept_perf, use_container_width=True)
with col_b:
    st.dataframe(project_perf, use_container_width=True)

st.markdown("---")
st.subheader("Revenue, Cost, and Delay Analysis")

rev_cost_query = """
SELECT
    Month,
    ROUND(SUM([Revenue Generated]), 2) AS revenue,
    ROUND(SUM([Operational Cost]), 2) AS cost
FROM operations
GROUP BY Month
ORDER BY Month;
"""
rev_cost = run_query(conn, rev_cost_query)

chart_col1, chart_col2 = st.columns(2)

with chart_col1:
    fig_rev_cost = px.line(
        rev_cost,
        x="Month",
        y=["revenue", "cost"],
        title="Revenue vs Cost Trend",
        markers=True,
    )
    st.plotly_chart(fig_rev_cost, use_container_width=True)

with chart_col2:
    fig_delay = px.bar(
        delay_perf,
        x="Department",
        y="delayed_tasks",
        color="Department",
        title="Department-wise Delayed Tasks",
    )
    st.plotly_chart(fig_delay, use_container_width=True)

st.markdown("---")
st.subheader("Team Productivity and Distribution")

vis_col1, vis_col2, vis_col3 = st.columns(3)

with vis_col1:
    fig_dept_tasks = px.bar(
        dept_perf,
        x="Department",
        y="total_tasks",
        color="Department",
        title="Department Performance Comparison",
    )
    st.plotly_chart(fig_dept_tasks, use_container_width=True)

with vis_col2:
    status_dist = filtered_df["Task Status"].value_counts().reset_index()
    status_dist.columns = ["Task Status", "Count"]
    fig_pie = px.pie(status_dist, names="Task Status", values="Count", title="Task Status Distribution")
    st.plotly_chart(fig_pie, use_container_width=True)

with vis_col3:
    fig_emp = px.bar(
        employee_prod,
        x="Employee ID",
        y="completed_tasks",
        title="Top 15 Employee Productivity",
    )
    st.plotly_chart(fig_emp, use_container_width=True)

st.markdown("---")
st.subheader("Searchable Data Table")
st.dataframe(filtered_df, use_container_width=True)

# Download report.
excel_bytes = to_excel_bytes(filtered_df)
st.download_button(
    label="Download Filtered Report (Excel)",
    data=excel_bytes,
    file_name=f"operations_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx",
    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
)

csv_data = filtered_df.to_csv(index=False).encode("utf-8")
st.download_button(
    label="Download Filtered Report (CSV)",
    data=csv_data,
    file_name=f"operations_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
    mime="text/csv",
)

st.caption("Tip: Use sidebar filters to perform department-wise, region-wise, and employee-level analysis.")
