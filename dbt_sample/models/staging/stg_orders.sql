select
  cast(order_id as varchar) as order_id,
  cast(customer_id as varchar) as customer_id,
  cast(customer_name as varchar) as customer_name,
  upper(cast(country as varchar)) as country,
  cast(order_ts as timestamp) as order_ts,
  cast(order_date as date) as order_date,
  cast(product as varchar) as product,
  cast(quantity as integer) as quantity,
  cast(unit_price as decimal(18,2)) as unit_price,
  upper(cast(status as varchar)) as status,
  cast(gross_amount as decimal(18,2)) as gross_amount,
  cast(net_amount as decimal(18,2)) as net_amount
from {{ source('raw', 'orders_enriched') }}
