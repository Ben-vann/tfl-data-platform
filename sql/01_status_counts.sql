SELECT
    line_name,
    status_description,
    COUNT(*) AS observations
FROM line_status
GROUP BY
    line_name,
    status_description
ORDER BY
    line_name,
    observations DESC;