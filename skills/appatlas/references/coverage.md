# Coverage audit

Maintain `coverage-matrix.md` at the crawl root. Give **each screen and feature** one evidence tag per requested viewport and theme. Split distinct claims into separate rows. Keep the feature verdict in a separate column.

| Coverage | Meaning |
| --- | --- |
| `seen` | Observed directly in the UI. Link the safe screenshot or describe the observation. |
| `documented` | Supported only by the target's own documentation. Cite the page and heading. |
| `inferred` | Deduced from other evidence. Explain the basis and mark the claim unverified. |
| `unreachable` | A gate or technical limit prevented access to the screen, width or theme. Record why. |
| `untested` | No direct check or other evidence for the claim, including actions outside the mode. |
| `skipped-privacy` | Excluded by the privacy list or unexpected personal data. Anonymous layout notes only. |
| `skipped-terms` | Terms, unresolved permission or public robots rules excluded the item. Refer to step 0. |

Use exclusion tags before considering other evidence. For a safe, visible gate, the barrier is `seen` with state `gated`, the protected view is `unreachable`, and the upgrade action is `untested`. Never imply a successful journey from a visible control.

## Feature verdicts

- **WALKED** — the feature itself was exercised and evidenced.
- **SHALLOW** — a control was visible but its own UI was never opened.
- **INTENTIONALLY-SKIPPED** — deliberately excluded. Give the reason.
- **MISSED** — an in-scope feature still needs investigation.

| Screen or feature | Width | Theme | Coverage | Feature verdict | Evidence or reason |
| --- | --- | --- | --- | --- | --- |
| Map legend | 820 | light | seen | WALKED | Key opened a read-only modal |
| Export action | 820 | light | untested | INTENTIONALLY-SKIPPED | Metered action |
| Map overview | 390 | dark | unreachable | — | Browser minimum width exceeded 390 |

Mirror the evidence tag on each captured screen in `screens.json`. Keep uncaptured rows in the matrix only. Do not invent screenshot files, graph links or placeholder records. Revisit only permitted gaps and preserve reasons for remaining exclusions.
