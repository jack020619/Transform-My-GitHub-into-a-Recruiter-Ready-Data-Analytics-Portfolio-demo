-- ============================================================
-- Telco Customer Churn — extraction & cleaning
-- Joins the four source tables into a single model-ready view.
-- Target: PostgreSQL 14+
-- ============================================================

DROP VIEW IF EXISTS vw_churn_dataset;

CREATE VIEW vw_churn_dataset AS
WITH support AS (
    SELECT
        customer_id,
        COUNT(*)                              AS support_tickets,
        AVG(resolution_hours)                 AS avg_resolution_hours
    FROM support_tickets
    GROUP BY customer_id
)
SELECT
    c.customer_id,
    c.gender,
    c.senior_citizen,
    c.tenure,
    c.contract                                AS "Contract",
    s.internet_service,
    (s.online_security  = 'Yes')::int         AS has_online_security,
    (s.tech_support     = 'Yes')::int         AS has_tech_support,
    b.payment_method                          AS "PaymentMethod",
    b.paperless_billing,
    b.monthly_charges                         AS "MonthlyCharges",
    -- 11 rows have blank TotalCharges (new customers) -> default to monthly
    COALESCE(NULLIF(b.total_charges, '')::numeric, b.monthly_charges) AS total_charges,
    COALESCE(sup.support_tickets, 0)          AS support_tickets,
    COALESCE(sup.avg_resolution_hours, 0)     AS avg_resolution_hours,
    c.churn                                   AS "Churn"
FROM customers        c
JOIN services         s   ON s.customer_id = c.customer_id
JOIN billing          b   ON b.customer_id = c.customer_id
LEFT JOIN support     sup ON sup.customer_id = c.customer_id
WHERE c.tenure IS NOT NULL;

-- Quick sanity check: overall churn rate
-- SELECT AVG(("Churn" = 'Yes')::int) AS churn_rate FROM vw_churn_dataset;
