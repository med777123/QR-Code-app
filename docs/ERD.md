# Phase 02-A entity relationship diagram

```mermaid
erDiagram
  CUSTOM_USER ||--o{ BUSINESS_MEMBERSHIP : belongs
  CUSTOM_USER ||--o{ INVITATION : sends
  CUSTOM_USER ||--o{ AUDIT_LOG : acts
  BUSINESS_TYPE ||--o{ BUSINESS : classifies
  BUSINESS ||--|| BUSINESS_PROFILE : owns
  BUSINESS ||--o{ BUSINESS_LOCATION : owns
  BUSINESS ||--o{ BUSINESS_MEMBERSHIP : grants
  BUSINESS ||--o{ INVITATION : issues
  BUSINESS ||--o{ ROLE : defines
  ROLE }o--o{ PERMISSION : grants
  ROLE ||--o{ BUSINESS_MEMBERSHIP : assigns
  ROLE ||--o{ INVITATION : proposes
  BUSINESS ||--o{ SUBSCRIPTION : subscribes
  SUBSCRIPTION_PLAN ||--o{ SUBSCRIPTION : prices
  SUBSCRIPTION ||--o{ SUBSCRIPTION_HISTORY : records
  BUSINESS ||--o{ SUBSCRIPTION_HISTORY : isolates
  BUSINESS ||--o{ AUDIT_LOG : scopes
```

`BusinessType`, `Permission` and `SubscriptionPlan` are global reference data. `Role` may be global only when `business_id` is null; normal business roles are tenant-owned. Every tenant child used by an API, export or job has a direct `business_id` to support indexed filtering and future RLS policies.
