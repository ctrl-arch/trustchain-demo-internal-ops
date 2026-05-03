# TrustChain Demo: Internal Ops / PeopleOps Portal

This repository is intentionally designed for TrustChain validation of an internal enterprise application.

## Recommended TrustChain context

- Application Type: Internal Tool / Enterprise Backoffice
- Exposure: Internal Network
- Data Sensitivity: PII / Employee Records
- Environment: Staging or Development

## Expected TrustChain outcome

This repo should produce lower final risk than the fintech repo even where some dependencies are reachable and vulnerable.

The point of this scenario is to prove TrustChain context handling:

- Same or similar vulnerability severity should not automatically mean same final risk.
- Reachable dependencies should still be flagged.
- Internal exposure and non-production environment should reduce final risk.
- Explanations must explicitly say that internal/stage/dev context reduces the final risk.

## Reachability expectations

| Dependency | Expected TrustChain reachability | Reason |
|---|---|---|
| Flask==0.12.2 | Used in Application | Web application factory and route registration |
| requests==2.23.0 | Used in Application | HR profile gateway client |
| PyYAML==5.3.1 | Used in Application | HR bulk import YAML parser |
| urllib3==1.25.7 | Transitive / Application path | Requests networking stack |
| Jinja2==2.10.1 | Used in Tests | Imported only by tests/template_render_test.py |
| Django==2.2.0 | Not Used | Legacy manifest-only dependency |
| log4j-core:2.14.1 | Not Used / Isolated legacy module | Present in archived Java adapter but not called from Flask entrypoint |

## Demo value

Use this repo immediately after the fintech demo to show that TrustChain does not simply sort by CVSS. It combines reachability, graph impact, exploit maturity, vulnerability intelligence, and user-selected context.
