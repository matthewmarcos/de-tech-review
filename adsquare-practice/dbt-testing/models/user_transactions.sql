-- User transactions: joins users with their transactions
select
  u.user_id,
  u.country,
  u.signup_date,
  u.age,
  u.platform,
  t.transaction_id,
  t.amount,
  t.timestamp as transaction_timestamp,
  t.status,
  t.payment_method
from {{ ref('users') }} u
left join {{ ref('transactions') }} t on u.user_id = t.user_id
