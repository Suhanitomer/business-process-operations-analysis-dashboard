-- 1. Department-wise analysis
SELECT
    Department,
    COUNT(*) AS total_tasks,
    SUM(CASE WHEN [Task Status] = 'Completed' THEN 1 ELSE 0 END) AS completed_tasks,
    ROUND(AVG([Team Performance Score]), 2) AS avg_team_performance,
    ROUND(AVG([Customer Satisfaction Score]), 2) AS avg_customer_satisfaction
FROM operations
GROUP BY Department
ORDER BY total_tasks DESC;

-- 2. Project performance analysis
SELECT
    [Project Name],
    COUNT(*) AS total_tasks,
    ROUND(AVG([Task Completion Days]), 2) AS avg_completion_days,
    ROUND(SUM([Revenue Generated]), 2) AS total_revenue,
    ROUND(SUM([Operational Cost]), 2) AS total_cost,
    ROUND(SUM([Revenue Generated]) - SUM([Operational Cost]), 2) AS total_profit
FROM operations
GROUP BY [Project Name]
ORDER BY total_profit DESC;

-- 3. Delayed tasks analysis
SELECT
    Department,
    [Task Priority],
    COUNT(*) AS delayed_tasks
FROM operations
WHERE [Delay Status] = 'Delayed'
GROUP BY Department, [Task Priority]
ORDER BY delayed_tasks DESC;

-- 4. Cost vs revenue analysis
SELECT
    Month,
    ROUND(SUM([Budget Used]), 2) AS budget_used,
    ROUND(SUM([Operational Cost]), 2) AS operational_cost,
    ROUND(SUM([Revenue Generated]), 2) AS revenue_generated,
    ROUND(SUM([Revenue Generated]) - SUM([Operational Cost]), 2) AS monthly_profit
FROM operations
GROUP BY Month
ORDER BY Month;

-- 5. Employee productivity tracking
SELECT
    [Employee ID],
    COUNT(*) AS total_tasks,
    SUM(CASE WHEN [Task Status] = 'Completed' THEN 1 ELSE 0 END) AS completed_tasks,
    ROUND(AVG([Hours Worked]), 2) AS avg_hours_worked,
    ROUND(SUM([Revenue Generated]), 2) AS employee_revenue
FROM operations
GROUP BY [Employee ID]
ORDER BY completed_tasks DESC, employee_revenue DESC;

-- 6. KPI calculations
SELECT
    ROUND(SUM([Revenue Generated]) / NULLIF(SUM([Operational Cost]), 0), 2) AS operational_efficiency,
    ROUND(AVG([Task Completion Days]), 2) AS avg_task_completion_time,
    ROUND((SUM([Budget Used]) / NULLIF(SUM([Budget Allocated]), 0)) * 100, 2) AS cost_utilization_percent,
    ROUND((SUM(CASE WHEN [Task Status] = 'Completed' THEN 1 ELSE 0 END) * 100.0) / COUNT(*), 2) AS productivity_rate
FROM operations;
