import csv
import random
from datetime import datetime, timedelta


random.seed(42)


def bounded_gauss(mu: float, sigma: float, low: float, high: float) -> float:
    return max(low, min(high, random.gauss(mu, sigma)))


def generate_rows(num_records: int = 4200):
    departments = ["Operations", "IT", "Finance", "HR", "Sales", "Customer Support", "Logistics", "Marketing"]
    projects = [
        "ERP Migration", "Client Onboarding", "Supply Chain Optimization", "Cost Reduction Program",
        "Customer Retention Drive", "Digital Transformation", "Compliance Audit", "Forecasting Improvement",
        "CRM Upgrade", "Workforce Planning",
    ]
    task_statuses = ["Completed", "In Progress", "Pending", "Delayed"]
    priorities = ["Low", "Medium", "High", "Critical"]
    regions = ["North America", "Europe", "APAC", "Middle East", "Latin America", "Africa"]

    start_date = datetime(2024, 1, 1)
    end_date = datetime(2026, 4, 30)

    rows = []
    for _ in range(num_records):
        employee_id = f"EMP{1000 + random.randint(1, 650)}"
        department = random.choice(departments)
        project = random.choice(projects)
        task_priority = random.choices(priorities, weights=[0.2, 0.4, 0.3, 0.1], k=1)[0]

        assigned_date = start_date + timedelta(days=random.randint(0, (end_date - start_date).days))

        base_duration = random.randint(2, 30)
        priority_factor = {"Low": 1.3, "Medium": 1.0, "High": 0.9, "Critical": 0.8}[task_priority]
        duration_days = max(1, int(base_duration * priority_factor + random.gauss(0, 2)))

        task_status = random.choices(task_statuses, weights=[0.55, 0.25, 0.12, 0.08], k=1)[0]
        completion_date = ""
        delay_status = "On Time"
        completion_days = ""

        if task_status in ["Completed", "Delayed"]:
            completion_dt = assigned_date + timedelta(days=duration_days)
            completion_date = completion_dt.strftime("%Y-%m-%d")
            completion_days = duration_days
            sla_days = random.randint(5, 22)
            if duration_days > sla_days or task_status == "Delayed":
                delay_status = "Delayed"

        hours_worked = round(max(1, random.gauss(28, 10)), 2)
        budget_allocated = round(random.uniform(2000, 30000), 2)
        budget_used_ratio = bounded_gauss(0.83, 0.2, 0.35, 1.35)
        budget_used = round(budget_allocated * budget_used_ratio, 2)
        operational_cost = round(budget_used * random.uniform(0.85, 1.2), 2)
        team_performance = round(bounded_gauss(77, 12, 35, 100), 1)
        satisfaction = round(bounded_gauss(4.0, 0.7, 1, 5), 2)

        revenue_multiplier = {
            "Operations": 2.2, "IT": 2.6, "Finance": 1.9, "HR": 1.3,
            "Sales": 3.3, "Customer Support": 1.8, "Logistics": 2.4, "Marketing": 2.8,
        }[department]
        completion_bonus = 1.2 if task_status == "Completed" else 0.75
        revenue_generated = round(
            max(500, budget_used * revenue_multiplier * completion_bonus * random.uniform(0.75, 1.25)), 2
        )

        budget_variance = round(budget_allocated - budget_used, 2)
        profit = round(revenue_generated - operational_cost, 2)
        operational_efficiency = round(revenue_generated / operational_cost, 4) if operational_cost else ""
        cost_utilization = round((budget_used / budget_allocated) * 100, 2) if budget_allocated else ""
        month = assigned_date.strftime("%Y-%m")

        rows.append({
            "Employee ID": employee_id,
            "Department": department,
            "Project Name": project,
            "Task Status": task_status,
            "Task Priority": task_priority,
            "Assigned Date": assigned_date.strftime("%Y-%m-%d"),
            "Completion Date": completion_date,
            "Hours Worked": hours_worked,
            "Budget Allocated": budget_allocated,
            "Budget Used": budget_used,
            "Operational Cost": operational_cost,
            "Client Region": random.choice(regions),
            "Team Performance Score": team_performance,
            "Delay Status": delay_status,
            "Revenue Generated": revenue_generated,
            "Customer Satisfaction Score": satisfaction,
            "Task Completion Days": completion_days,
            "Budget Variance": budget_variance,
            "Profit": profit,
            "Operational Efficiency": operational_efficiency,
            "Cost Utilization %": cost_utilization,
            "Month": month,
        })
    return rows


def write_csv(path, rows, columns):
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=columns)
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    rows = generate_rows(4200)

    raw_columns = [
        "Employee ID", "Department", "Project Name", "Task Status", "Task Priority", "Assigned Date",
        "Completion Date", "Hours Worked", "Budget Allocated", "Budget Used", "Operational Cost",
        "Client Region", "Team Performance Score", "Delay Status", "Revenue Generated",
        "Customer Satisfaction Score",
    ]
    clean_columns = raw_columns + [
        "Task Completion Days", "Budget Variance", "Profit", "Operational Efficiency", "Cost Utilization %", "Month"
    ]

    raw_rows = [{k: row[k] for k in raw_columns} for row in rows]

    write_csv("dataset/business_operations_raw.csv", raw_rows, raw_columns)
    write_csv("dataset/business_operations_cleaned.csv", rows, clean_columns)

    print("Generated dataset/business_operations_raw.csv (4200 rows)")
    print("Generated dataset/business_operations_cleaned.csv (4200 rows)")
