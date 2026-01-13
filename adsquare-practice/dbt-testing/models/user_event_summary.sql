-- User event summary: aggregates events per user by event type
select
  u.user_id,
  u.country,
  u.platform,
  count(case when e.event_type = 'page_view' then 1 end) as page_views,
  count(case when e.event_type = 'click' then 1 end) as clicks,
  count(case when e.event_type = 'impression' then 1 end) as impressions,
  count(case when e.event_type = 'conversion' then 1 end) as conversions,
  count(e.event_id) as total_events
from {{ ref('users') }} u
left join {{ ref('events') }} e on u.user_id = e.user_id
group by u.user_id, u.country, u.platform
