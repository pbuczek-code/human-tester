# Defensive security, accounts and privacy

Use non-sensitive implementation evidence, policies and isolated tests with synthetic identities. Only accept pre-sanitized summaries for deployment settings. Use ordinary read-only observation on authorized public pages. Do not probe live systems, try credentials or retrieve real user records. This review cannot certify security or legal compliance.

## Security

Identify the component enforcing each applicable rule. HTTPS protects transport. It cannot establish who may change an order, how a query is built or where a download is stored.

| Boundary | Evidence to look for |
| --- | --- |
| Input to storage | Server-side types and bounds, parameterized SQL for values, explicit choices for dynamic sort fields or identifiers. A form accepting apostrophes is an input check only. |
| URLs | Separate authorization for the referenced object, approved redirect destinations and restrictions on server-side remote fetches. Identify the specific rule instead of a generic "URL injection" label. |
| Rendering and files | Context-appropriate output encoding, sanitization for permitted rich text, upload limits and permitted types, private storage and download authorization where required. |
| Browser and session | Session expiry and invalidation, suitable cookie protections, origin restrictions, relevant protections for state changes such as CSRF prevention for cookie-based authentication. |
| Operations and cost | Server-owned price, quotas and role checks. Appropriate limits for paid operations and public submissions. Verify provider event authenticity before granting access. |
| Configuration | Use pre-sanitized CI findings for client/server separation, service permissions, safe errors, headers and dependency checks. Never open the underlying configuration or request values. |

## Accounts and permissions

Build a small table of roles, resources and expected decisions from product rules. For example, an owner can read a synthetic draft, a teammate can see a shared copy and a removed teammate loses that access. Compare with server policies and allow/deny tests. Include sign-out, expired invitations, role changes and switching organizations when applicable.

A hidden button or a login redirect proves only what the interface did. If storage or hosting controls are external, identify the missing policy or test result. Mark critical enforcement unresolved until verified. A static public portfolio may have no protected resources.

## Privacy

Follow one synthetic record through isolated fixtures for storage, analytics, notifications and deletion where supported. Compare what is collected and retained with what the product promises. Use pre-sanitized test assertions for retained data after sign-out or account changes. Never read raw logs, browser storage, cookies or session history. If a source might contain private material, skip it and record the missing evidence.

For deeper requirements consult [OWASP ASVS](https://asvs.owasp.org/), [Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) and [SQL injection prevention](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html).
