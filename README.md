# Business Process and Operations Analysis Dashboard

A beginner-to-intermediate Business Analyst portfolio project built using Python, SQL, Excel, and Streamlit.

This project simulates a real operations reporting environment and helps stakeholders monitor workflow execution, cost-revenue performance, productivity, delays, and customer outcomes.

## Project Highlights

- Realistic operations dataset with 4200 records
- Data preparation and KPI-ready feature engineering
- SQL-based business analysis queries
- Interactive Streamlit dashboard for operational decision-making
- Downloadable filtered reports (CSV and Excel)
- Recruiter-friendly and interview-explainable project structure

## Dashboard Preview

![Dashboard Overview](screenshots/dashboard_overview.svg)
![KPI Section](screenshots/kpi_section.svg)
![Department Filter View](screenshots/department_filter_view.svg)

## Business KPIs Tracked

- Operational Efficiency = Revenue / Operational Cost
- Average Task Completion Time
- Cost Utilization = Budget Used / Budget Allocated
- Revenue Growth (Month-over-Month)
- Productivity Rate = Completed Tasks / Total Tasks

## Features

- KPI cards with executive-level summary
- Department-wise and region-wise analysis
- Revenue vs cost trend tracking
- Delay and SLA-style bottleneck analysis
- Team productivity and performance comparison
- Searchable records and smart filters
- Export-ready reporting layer

## Tech Stack

- Python
- Pandas
- SQL (SQLite)
- Streamlit
- Plotly
- Excel export via OpenPyXL

## Folder Structure

```text
Business Process and Operations Analysis Dashboard/
├── app.py
├── generate_dataset.py
├── requirements.txt
├── README.md
├── dataset/
│   ├── business_operations_raw.csv
│   └── business_operations_cleaned.csv
├── sql_queries/
│   └── business_analysis_queries.sql
├── screenshots/
│   ├── dashboard_overview.svg
│   ├── kpi_section.svg
│   └── department_filter_view.svg
└── notebooks/
```

## Setup Instructions

1. Install dependencies

```bash
pip install -r requirements.txt
```

2. Generate dataset

```bash
python generate_dataset.py
```

3. Run dashboard

```bash
streamlit run app.py
```

4. Open `http://localhost:8501`

## SQL Coverage

The SQL file includes examples for:

- department-wise performance
- project performance
- delayed task analysis
- cost vs revenue analysis
- employee productivity analysis
- KPI calculations

See: `sql_queries/business_analysis_queries.sql`

## Sample Insights

- A few departments consistently drive higher operational throughput.
- Delay concentration can indicate resource or process bottlenecks.
- Cost utilization above 100% highlights potential budget overrun areas.
- Higher team performance score trends often align with better completion outcomes.

## Resume-Ready Description

Developed an interactive Business Process and Operations Analysis Dashboard using Python, SQL, Excel, and Streamlit to track operational KPIs, analyze workflow delays, compare department performance, and evaluate cost-revenue efficiency. Implemented data cleaning, SQL analytics, dynamic filters, visual dashboards, and downloadable reports for business decision support.
