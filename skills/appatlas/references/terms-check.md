# Step 0 — check terms before capture

Required in `look-only`, recommended in `full`. Before screenshots, recordings, page dumps or other capture, read the target's current terms of service and acceptable use policy for the intended access and use. Check automated access, recording and screenshots, scraping, and competitive research separately. Check sharing restrictions before publication. Use the applicable account, app and site policies.

For public pages, read and respect the applicable `robots.txt` rules before visiting routes. Exclude disallowed paths and mark them `skipped-terms`. Robots permission alone does not clear a terms restriction. Use one request at a time, pause between navigations, honor crawl delays and rate limits, and back off on throttling. Never retry around a block.

## Decision

- **OK** — the proposed scope is permitted. Record applicable conditions and stay within them.
- **ASK-OWNER** — policy missing, ambiguous, conflicting, or permission required. Flag what needs clarification.
- **NO** — the proposed use is prohibited. Exclude the prohibited work.

Use the most restrictive applicable decision. On **ASK-OWNER** or **NO**, stop before capture or dispatch and ask the user about obtaining permission or narrowing scope. Record affected items as `skipped-terms`. Resume only after a fresh **OK** for the revised scope or documented authorization. A request to continue alone cannot override restrictions.

## Recon log template

Copy into the briefing. For each relevant clause include the policy URL, heading or section number, and a precise quote of **fewer than 15 words** (14 maximum). If the source or clause is absent, record that gap and use ASK-OWNER instead of inventing evidence.

```text
Target / scope / intended use / date checked:
Terms and acceptable use URLs / versions:
Topic                    | Decision          | Source, clause, short quote | Limits
Automated access         | OK / ASK-OWNER / NO |                           |
Recording / screenshots  |                     |                           |
Scraping                 |                     |                           |
Competitive research     |                     |                           |
Public robots.txt URL / applicable rules / excluded paths / pacing:
Overall decision / scope cleared / evidence of permission if needed:
Question for user if blocked:
```
