---
name: record-decision
description: Record a product (PD) or technical (ADR) decision in the repo. Use when something agreed with Mateusz changes scope, architecture, data format, an algorithm or project rules.
---

1. Product ("what and why") → `docs/product/decisions/PD-XXX-<slug>.md`; technical ("how") → `docs/tech/adr/XXXX-<slug>.md`.
   Number = highest existing + 1. Use the template in that directory.
2. Link to requirements (`R-xx`). If the decision changes a requirement, update `docs/product/requirements.md` too.
3. Do not edit accepted decisions; a new decision sets the old one's status to "superseded by …".
4. Close the related question in `docs/product/open-questions.md`.
5. Commit and push to `main`.
