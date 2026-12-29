# Look-only research mode

Choose `mode: look-only` at recon for observational research on an app or site. It applies to the orchestrator and every agent, including audit, recovery, retakes, and mobile work. These rules override conflicting full-mode instructions. If an action's effect is uncertain, leave it untested. Never switch modes to fill a gap.

## Before looking

1. Complete [step 0](terms-check.md) before capture. Work only within the cleared scope, in public views or an already authorized session. If access requires sign-in, record the gate. Never enter credentials or start onboarding.
2. Put the mode, terms decision, [viewport set](viewports.md), and `skip-list` in the briefing. Check the destination before following a link and the visible content before each save, including after scrolling or opening a menu.
3. Specify route patterns, page types, and keywords that must never be captured. Include personal data, people or team views with real names, billing, and memory or notes containing real content. Extend the list for the target. Use general patterns, never real identifiers.

## Allowed interactions only

- Follow read-only navigation links and nav items. Scroll and hover.
- Open and close menus, tabs, dropdowns, accordions, popovers, and read-only detail modals. Use Escape to dismiss or return to the previous tab or collapsed state. Never select a value or change a preference.
- Open a wizard only if opening it cannot create a draft or consume quota. Observe step one, then close with Escape without typing or advancing.

## Never do these in look-only

- Type or paste in **any** field, including search, or submit anything. Never fill wizards, complete onboarding, create anything, toggle settings (including themes), upload, invite, message, connect OAuth, or operate plan, trial, checkout or billing controls.
- Never run a metered action, even with a full-mode allowance. Avoid links with side effects such as marking a message read. Never make a change with the intention of undoing it.
- Never remove overlays, run the paywall snippet, change the DOM, or bypass gates. Record the visible barrier as `gated` and leave the underlying feature untested. Stop there even if the content appears to be loaded behind it.
- Never batch actions with capture, auto-record a journey, or use recovery, deep links or mobile tools to extend the allowlist.

## What to retain

Inspect without saving first. If personal data appears unexpectedly, **do not save the screenshot**, even temporarily. Keep only anonymous layout notes in the coverage matrix marked `skipped-privacy`. Omit text dumps, identifiers, URLs with private values, recordings, thumbnails, and screen records for that view. If a safe preview is impossible, skip capture.

Describe layout and behavior in your own words. Summarize spec and record copy using the [field rules](schema.md). Quote at most 15 words verbatim only when the wording itself is the finding. The terms log has a stricter limit. Distinguish observation from inference using [coverage](coverage.md).

Keep the atlas local and private by default. Before any publication or upload, check screenshots, thumbnails, specs, links, filenames, records, extra tabs and the final HTML for private material and restricted copy. Resolve findings and verify terms permit the intended sharing. Require explicit user approval for the specific publication and audience, even for private hosting. A request for a browsable index alone leaves it local.
