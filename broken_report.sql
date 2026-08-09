-- This is the current query powering the "Spend by Campaign" dashboard tile.
-- Stakeholders have flagged that the numbers look too high compared to the
-- ad platform's own reporting UI. Find the bug and fix it.

-- SELECT
--     c.campaign_name, c.campaign_id,
--     ROUND(SUM(p.spend), 2) AS reported_spend
-- FROM campaigns c
-- JOIN ad_performance p ON c.campaign_id = p.campaign_id
-- JOIN creatives cr ON cr.campaign_id = c.campaign_id
-- GROUP BY c.campaign_id;

-- select * from ad_performance as p where p.campaign_id = "C1";
select * from creatives;
-- select * from ad_performance;
-- select * from campaigns;

-- select * from campaigns c 
-- join ad_performance p on c.campaign_id = p.campaign_id;