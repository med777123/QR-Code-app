# PostgreSQL RLS evaluation — Phase 02-A

RLS is retained as a complementary defence, not a replacement for application authorization.

## Observed state

The Docker command `python manage.py check_rls_readiness` reported on 29 November 2026:

```text
role=esix_app
superuser=true
bypass_rls=true
owns_tenant_tables=true
all_tenant_tables_present=true
role_split_ready=false
rls_policies_ready=false
rls_runtime_ready=false
```

The command inventories all nine tenant-bearing/root tables and separately checks role separation, `ENABLE/FORCE ROW LEVEL SECURITY`, and policy presence. The Phase 01 role is the cluster bootstrap superuser and table owner. PostgreSQL superusers and roles with `BYPASSRLS` bypass policies; table owners also bypass them unless `FORCE ROW LEVEL SECURITY` is active. Enabling policies under this topology would therefore provide misleading assurance.

## Required production topology

1. a migration role owns schema objects and is unavailable to the application runtime;
2. a non-owner runtime role has only required DML privileges and neither `SUPERUSER` nor `BYPASSRLS`;
3. tenant tables enable and force RLS with matching `USING` and `WITH CHECK` policies;
4. each transaction sets a validated local tenant context, then clears it automatically at transaction end;
5. automated tests exercise select, insert, update, delete, joins and missing-context denial with the runtime role.

Effective policies are deferred until this role split is implemented and testable in every environment. Application-layer tenant filtering remains mandatory now.
