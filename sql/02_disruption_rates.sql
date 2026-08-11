SELECT
    line_name,
    COUNT(*) AS total_observations,
    SUM(
        CASE
            WHEN status_description != 'Good Service'
            THEN 1
            ELSE 0
        END
    ) AS disrupted_observations,
    ROUND(
        100.0 * SUM(
            CASE
                WHEN status_description != 'Good Service'
                THEN 1
                ELSE 0
            END
        ) / COUNT(*),
        1
    ) AS disruption_percentage
FROM line_status
GROUP BY line_name
ORDER BY disruption_percentage DESC;