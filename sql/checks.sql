-- A: row count and cost totals
SELECT COUNT(*) AS row_count,
       ROUND(SUM(BilledCost), 2) AS total_billed,
       ROUND(SUM(EffectiveCost), 2) AS total_effective
FROM billing;

-- B: effective cost by service
SELECT ServiceName, SUM(EffectiveCost) AS total_cost
FROM billing
GROUP BY ServiceName
ORDER BY total_cost DESC;

-- C: negative rows by service
SELECT ServiceName, COUNT(*) AS negative_rows
FROM billing
WHERE EffectiveCost < 0
GROUP BY ServiceName
ORDER BY negative_rows DESC;