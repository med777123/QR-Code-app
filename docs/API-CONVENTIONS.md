# API conventions — Phase 02-A

- Base path: `/api/v1/`; JSON UTF-8; UUIDs are opaque and never encode business meaning.
- The browser authenticates with a Django session and CSRF protection. Unauthenticated tenant endpoints return 403 under the current DRF session convention.
- A user selects a business with its public slug at `POST /api/v1/tenant-context/`. The backend verifies an active membership and writes the validated UUID to the server-side session.
- A submitted `business_id`, header or modified object UUID never establishes tenant authority.
- Tenant endpoints require `IsAuthenticated`, a resolved `request.tenant`, and a named backend permission.
- Object detail lookup starts from `Model.objects.for_business(request.tenant.business)`. A foreign or unknown UUID produces the same 404 response.
- Global lists are derived from active memberships, not from unrestricted business queries.
- Files use `tenants/{business_uuid}/{category}/{safe_filename}`. Exports and background-job envelopes receive a server-validated business UUID and re-scope every object lookup.
- Business errors must not disclose whether a foreign resource exists. Field validation remains a 400; missing tenant permission is 403; scoped object absence is 404.
- OpenAPI remains available at `/api/v1/schema/` and Swagger UI at `/api/v1/docs/`.
