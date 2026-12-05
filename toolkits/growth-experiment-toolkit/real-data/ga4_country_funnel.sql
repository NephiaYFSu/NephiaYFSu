-- GoogleSQL: public, obfuscated Google Merchandise Store event data.
-- Run in BigQuery US location using your own authorized project.
-- One row per country x device, session-level denominator; no experimental assignment.
-- Full 3-month public sample. Change both dates together for other windows.
WITH events AS (
  SELECT user_pseudo_id,
    (SELECT ep.value.int_value FROM UNNEST(event_params) ep
      WHERE ep.key='ga_session_id' LIMIT 1) AS session_id,
    event_timestamp, event_name,
    COALESCE(NULLIF(geo.country,''),'(unknown)') AS country,
    COALESCE(NULLIF(device.category,''),'(unknown)') AS device
  FROM `bigquery-public-data.ga4_obfuscated_sample_ecommerce.events_*`
  WHERE _TABLE_SUFFIX BETWEEN '20201101' AND '20210131'
),
sessions AS (
  SELECT user_pseudo_id, session_id,
    ARRAY_AGG(STRUCT(country,device) ORDER BY event_timestamp,event_name,country,device LIMIT 1)[OFFSET(0)] AS first_event,
    LOGICAL_OR(event_name='view_item') AS viewed,
    LOGICAL_OR(event_name='add_to_cart') AS cart,
    LOGICAL_OR(event_name='begin_checkout') AS checkout,
    LOGICAL_OR(event_name='purchase') AS purchase
  FROM events
  WHERE user_pseudo_id IS NOT NULL AND session_id IS NOT NULL
  GROUP BY user_pseudo_id,session_id
)
SELECT first_event.country AS country,
       first_event.device AS device,
       COUNT(*) AS sessions,
       COUNT(DISTINCT user_pseudo_id) AS observed_users,
       COUNTIF(viewed) AS view_sessions,
       COUNTIF(cart) AS cart_sessions,
       COUNTIF(checkout) AS checkout_sessions,
       COUNTIF(purchase) AS purchase_sessions,
       COUNTIF(cart AND checkout) AS cart_and_checkout_sessions,
       COUNTIF(checkout AND purchase) AS checkout_and_purchase_sessions,
       SAFE_DIVIDE(COUNTIF(purchase),COUNT(*)) AS session_purchase_rate,
       SAFE_DIVIDE(COUNTIF(cart AND checkout),COUNTIF(cart)) AS cart_checkout_cooccurrence_rate,
       SAFE_DIVIDE(COUNTIF(checkout AND purchase),COUNTIF(checkout)) AS checkout_purchase_cooccurrence_rate
FROM sessions
GROUP BY country,device
ORDER BY sessions DESC;
-- Co-occurrence is NOT a strictly ordered funnel. Events may skip stages.
-- Cross-session users may appear in multiple market/device cells: do not sum users.
-- No purchase-event count is substituted for purchase sessions.
