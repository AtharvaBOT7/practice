-- This is the current query powering the "Spend by Campaign" dashboard tile.
-- Stakeholders have flagged that the numbers look too high compared to the
-- ad platform's own reporting UI. Find the bug and fix it.
--
-- Write your corrected query below the original (or replace it) and save.

-- select * from ad_performance;
-- select * from creatives;
-- select * from campaigns;

SELECT
    c.campaign_name,
    ROUND(SUM(p.spend), 2) AS reported_spend
FROM campaigns c
JOIN ad_performance p ON c.campaign_id = p.campaign_id
GROUP BY c.campaign_name;
