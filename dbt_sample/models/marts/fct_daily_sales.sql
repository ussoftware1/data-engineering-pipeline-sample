select
  order_date,
  country,
  count(*) as order_count,
  round(sum(gross_amount), 2) as gross_sales,
  round(sum(net_amount), 2) as net_sales
from {{ ref('stg_orders') }}
group by 1,2
