SELECT
    DATE_FORMAT(c.data_date, '%Y/%m/%d') AS date,
    c.campaign_id,
    c.campaign_name,
    SUM(r.revenue) AS total_revenue,
    SUM(c.cost) AS total_cost,
    SUM(r.revenue) - SUM(c.cost) AS total_profit,
    SUM(c.clicks) AS total_clicks,
    (SUM(r.revenue)/SUM(c.clicks)) / (SUM(c.cost)/SUM(c.clicks)) AS total_roi,
    SUM(c.cost)/SUM(c.clicks) AS avg_cpc,
    AVG(r.revenue) AS hourly_avg_revenue,
    SUM(CASE WHEN r.revenue - c.cost > 0 THEN 1 ELSE 0 END) AS positive_profit_hours
FROM cost_report c
LEFT JOIN revenue_report r
    ON c.campaign_id = r.campaign_id
    AND c.data_date = r.data_date
GROUP BY c.data_date, c.campaign_id, c.campaign_name
ORDER BY c.data_date, c.campaign_id;


