SELECT vertical, format, COUNT(*) AS notes,
 SUM(liked_count) AS likes, SUM(collected_count) AS saves,
 ROUND(SUM(collected_count)*1.0/NULLIF(SUM(liked_count),0),3) AS aggregate_save_like,
 ROUND(AVG(interactions),1) AS mean_interactions
FROM notes GROUP BY vertical, format ORDER BY vertical, format;
