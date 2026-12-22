# Defensive security, accounts and privacy

Work from available implementation, configuration, policy and isolated tests with synthetic identities. Use ordinary read-only observation on public sites. Do not probe live systems, try credentials or retrieve real user records. This review cannot certify security or legal compliance.

## Security

Identify the component enforcing each applicable rule. HTTPS protects transport. It cannot establish who may change an order, how a query is built or where a download is stored.

| Boundary | Evidence to look for |
| --- | --- |
| Input to storage | Server-side types and bounds, parameterized SQL for values, explicit choices for dynamic sort fields or identifiers. A form accepting apostrophes is an input check only. |
| URLs | Separate authorization for the referenced object, approved redirect destinations and restrictions on server-side remote fetches. Identify the specific rule instead of a generic "URL injection" label. |
| Rendering and files | Context-appropriate output encoding, sanitization for permitted rich text, upload limits and permitted types, private storage and download authorization where required. |
| Browser and session | Session expiry and invalidation, suitable cookie protections, origin restrictions, relevant protections for state changes such as CSRF prevention for cookie-based authentication. |
| Operations and cost | Server-owned price, quotas and role checks. Appropriate limits for paid operations and public submissions. Verify provider event authenticity before granting access. |
| Configuration | Separation of public settings and privileged credentials, scoped service access, safe error responses, relevant headers and dependency review results. Record only the location of a suspect credential. |

## Accounts and permissions

Build a small table of roles, resources and expected decisions from product rules. For example, an owner can read a synthetic draft, a teammate can see a shared copy and a removed teammate loses that access. Compare with server policies and allow/deny tests. Include sign-out, expired invitations, role changes and switching organizations when applicable.

A hidden button or a login redirect proves only what the interface did. If storage or hosting controls are external, identify the missing policy or test result. Mark critical enforcement unresolved until verified. A static public portfolio may have no protected resources.

## Privacy

Follow one synthetic record from entry to storage, analytics, notifications and deletion where supported. Compare what is collected and retained with what the product promises. Check what remains in the URL, logs, local storage, browser history and cached views after sign-out or switching accounts. Avoid recording real identifiers. If evidence contains sensitive material, summarize the observation without reproducing it.

For deeper requirements consult [OWASP ASVS](https://asvs.owasp.org/), [Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) and [SQL injection prevention](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html).
