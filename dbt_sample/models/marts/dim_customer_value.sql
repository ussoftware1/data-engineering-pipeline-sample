select
  customer_id,
  customer_name,
  country,
  count(*) as order_count,
  round(sum(net_amount), 2) as lifetime_net_value,
  min(order_date) as first_order_date,
  max(order_date) as latest_order_date
from {{ ref('stg_orders') }}
group by 1,2,3
