SELECT
    c.campaign_name, c.campaign_id,
    ROUND(SUM(p.spend), 2) AS reported_spend
FROM campaigns c
JOIN ad_performance p ON c.campaign_id = p.campaign_id
GROUP BY c.campaign_id;