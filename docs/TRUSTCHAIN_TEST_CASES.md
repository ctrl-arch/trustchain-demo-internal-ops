# TrustChain test cases: internal ops

## TC-OPS-001: Internal staging context reduces final risk

Select:

- Application Type: Internal Tool / Enterprise Backoffice
- Exposure: Internal Network
- Data Sensitivity: PII / Employee Records
- Environment: Staging or Development

Expected: reachable vulnerable dependencies should appear, but final risk should be materially lower than the fintech production scenario.

## TC-OPS-002: Reachability classification

Expected:

- Flask, requests, PyYAML, and urllib3 should show as Used in Application or application path.
- Jinja2 should show as Used in Tests.
- Django should show as Not Used.
- The archived Java adapter should not dominate the application risk if TrustChain reachability correctly identifies that it is isolated from the Python app entrypoint.

## TC-OPS-003: Explanation requirement

The explanation should say that risk is reduced because the app is internal and non-production, while still acknowledging employee PII and reachable package usage.
