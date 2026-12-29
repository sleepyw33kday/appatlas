# Appwalk playbook — templates, workflows, snippets

Choose the mode before recon capture. Apply it to every lane, recovery attempt, audit and retake. Use the [look-only rules](look-only-mode.md) throughout an observational crawl.

## AGENT-BRIEFING.md template

Write this file at the crawl root during recon; every crawl agent reads it FIRST. Contents:

```text
mode: full | look-only (select one)
terms: <step 0 decision + clause log, robots exclusions and pacing>
viewports: [1440, 820, 390]
themes: [light, dark] where supported
skip-list:
  routes: <excluded patterns, e.g. /billing/*, /team/*, /notes/*>
  page types: <personal data, named people/team lists, billing, memory/notes with real content>
  keywords: <target-specific warning terms, e.g. members, invoices, private notes>
```

Complete [step 0](terms-check.md) before capture (recommended for full, mandatory for look-only). Stop and ask on ASK-OWNER or NO. Adapt the list to the crawl. Include all privacy exclusions in look-only. Preview before every save. If personal data appears, save no screenshot and log only anonymous layout notes as `skipped-privacy`.

**Look-only briefing** — only follow read-only links/nav, scroll, hover, open and close menus, tabs, dropdowns, accordions, popovers and read-only detail modals (Escape). A safe wizard may open at step one, then close without input. Never type in any field, submit, complete onboarding, create, toggle settings, fill wizards, upload, invite, message, connect OAuth, use plans/billing or consume quota. Never remove overlays or bypass gates. Record barriers as `gated`. Summarize copy, quoting at most 15 words only when the wording itself is the finding. Keep local unless the user explicitly approves publication after a privacy pass.

1. **Environment**: app + one-line description; generic route patterns (full may include account/org/project slugs); base URLs (project pages vs org settings often differ — settings areas are frequently exempt from paywalls); the ONE Chrome tab ID to use ("do NOT create tabs; never touch tab <other> — user is using it"); the single ToolSearch line loading navigate, computer, read_page, get_page_text, javascript_tool, find, browser_batch (+ gif_creator only for key moments in full).
2. **Plan/quota status**: current tier, metered budgets (e.g. "responses 21/6,000"), what's gated, whether a trial is active, "do NOT touch billing/plan controls".
3. **Recovery**: in look-only wait, log a gate or unreachable screen, then move on. Include the following only in full mode — paywall-overlay removal snippet (below) + when to use; blank-shell recovery (`location.reload()` + scroll, 5–8s hydration waits); "if frozen after 2–3 retries, note it in spec and move on — orchestrator resolves".
4. **Capture workflow** (below), hard rules (from SKILL.md), GIF policy (full only, key moments only).
5. **Deliverable**: spec.md format (below) + "final message = 5–10 line summary: what the section does, real vs empty/gated data, surprises, files written".

## Per-page capture workflow

For each [viewport and theme](viewports.md), verify the actual width and appearance. Check the skip list before navigation and inspect for private content before every capture. Give each variant a unique filename and ID. Record actual viewport, theme, coverage and ISO capture date in each record. Log missing combinations in [coverage](coverage.md).

**Look-only** — follow a permitted link, wait for rendering and preview without saving. For safe views only, save a still and copy it as `<section>/screenshots/<page>--<state>--<width>-<theme>.jpg`. Repeat the privacy check after every scroll or permitted interaction. Do not batch captures, dump page text, record flows, or exercise controls outside the allowlist.

**Full** — use the existing workflow below, adding width and theme to filenames for variants.

1. `navigate` → wait 3–5s (SPAs hydrate lazily) → recovery snippet if needed.
2. Screenshot `save_to_disk: true` → `cp` temp path → `<section>/screenshots/<page>--<state>.jpg` (kebab-case; prefix by page so the index tree can filter by prefix).
3. `get_page_text` for content; `read_page` filter=interactive to enumerate controls. CAUTION: response-heavy pages can dump 50K+ chars — skip full page text there, rely on screenshots.
4. Scroll the whole page in steps, screenshot each new viewport of content.
5. Exercise reversible UI: every sub-tab, dropdown (screenshot open, Escape), filter, date-range, expander, row-detail modal. Toggled settings get reverted immediately.
6. Batch actions with `browser_batch` (click→wait→screenshot sequences); coordinates refer to the screenshot BEFORE the batch.

## spec.md format

```
# <Section>
Route(s): <route patterns in look-only, URLs in full>
Purpose: <paragraph>

## Page: <name> (<route>)
Layout: <regions, widgets>
Controls & behavior: <every control: what it does, options observed>
States: <empty/sample/gated/error — summarize in look-only, quote gates verbatim in full>
Screenshots: <filename — one-line what it shows>
Notes: <quirks, API calls, surprises>
```

Modals/wizards that matter get their own `## Modal:` block. Mark inferences `[unverified]`. Apply the [field-level copy rules](schema.md) to specs and structured records. In look-only, document only the safe first step of a wizard.

## Full only — Paywall overlay removal (client-side gate, server still serves data)

Never include this snippet in a look-only briefing. In full, run via javascript_tool after navigation; re-run after client-side route changes. Do NOT run while a modal you're inspecting is open (it removes big modals indiscriminately):

```js
document.querySelectorAll('[role="dialog"]').forEach(e=>e.remove());
document.querySelectorAll('div').forEach(e=>{const s=getComputedStyle(e);
  if(s.position==='fixed'&&parseFloat(s.zIndex)>10&&e.offsetWidth>1000&&e.offsetHeight>500)e.remove()});
document.body.style.overflow='auto';document.body.style.pointerEvents='auto';
```

Ethics/scope: this is cosmetic removal of a nag overlay on an account the user owns, to document pages the server willingly returns. It does not bypass server-side authorization — genuinely gated features stay gated; document those.

## Full only — Trial/checkout handoff

Never enter card/payment data. When a trial unlocks real documentation depth: open the checkout in a SECOND tab, tell the user "complete this if you want full depth; $X verification, $Y/mo after trial — I'll keep crawling meanwhile", and continue on the free tier. When it activates (banner/quota flips), update the briefing (limits, gates) and re-verify previously gated sections. If the user says "cancel it after", add it to the README post-crawl checklist IMMEDIATELY — then do it via the app's Billing (screenshot every step of the retention funnel; it's spec material) and verify "will not renew / access until <date>" state.

## Full only — Demo data policy

Use a real brand/site the user owns as the monitored/imported subject — AI-analysis and data features populate meaningfully where lorem stays empty. Authorize consuming actions individually: "you MAY run exactly ONE <generation> with topic X" — never blanket permission. Onboarding auto-runs may start consuming metered quota with zero confirmation; note the meter reading in the briefing and after each section.

## Review + fix loop

- Reviewers get NO browser. Each: read spec.md fully; script-verify every referenced screenshot exists and every file is referenced; `Read` 3–5 images to verify the spec's claims (labels, counts, states); check format; flag cross-section contradictions. Output: findings file with severity (high=wrong info, medium=broken ref, low=style) + per-section coverage verdict.
- One fixer agent applies HIGH+MEDIUM (+cheap LOW) fixes and appends a "Fixes applied" log to each findings file. Orchestrator spot-checks the top findings landed, then rebuilds the index.
- Orchestrator resolves conflicts reviewers can't (e.g. you know a dropdown was changed after the screenshot — you are the ground truth; correct the spec yourself).

## The index — enhanced viewer (primary) vs gallery-only (fallback)

**Default to the enhanced viewer** (`references/build_atlas.py`, driven by `screens.json` — see "Structured records + the enhanced viewer" below). It gives the auto-built tree, faceted tags, structure panel, and flow graph. Only fall back to the gallery-only builder if, for some reason, no structured records were produced.

**Gallery-only fallback** — thumbnail everything (`sips -Z 700 -s format jpeg -s formatOptions 50`, ≈25KB each; 280 thumbs ≈ 6–7MB, base64 ≈ +33%) and emit one self-contained HTML with: a HAND-authored app-hierarchy tree (each node `{label, section, filename-prefix}`, filters the gallery by prefix), a card grid (data-URI imgs, `loading="lazy"`), search, section chips, click→lightbox, and per-section spec text in a `<details>` panel. Token-level light/dark theming. (The enhanced viewer replaces the hand-authored tree with a data-built one; everything else is the same skeleton.)

Pitfalls that WILL bite (BOTH builders — the enhanced viewer inherits every one):
- Specs quoted into a `<script>` block: escape `</` as `<\/` in every JSON payload or an embedded `</script>` (e.g. a setup snippet in a spec) kills the page script.
- Keep the template pure ASCII (json.dumps default escaping handles payloads; use `&mdash;`-style entities and CSS `\25B8` escapes in static text) — served-without-charset previews mojibake otherwise.
- `<details><summary><button>` trees: a button's click handler with stopPropagation blocks expansion — explicitly set `details.open = true` when selecting a group node.
- Smoke-test via `python3 -m http.server --directory <dir>` + real browser + console read BEFORE publishing. `node --check` the extracted script.
- Full only — big GIFs: don't embed; keep in tree and send the best one directly to the user.

## Orchestrator bookkeeping

- README.md at crawl root = live index: status table (section | routes | ✅/🔄/⬜ + screenshot count), "what the app is" paragraph, known gates, post-crawl checklist (privacy and coverage checks in look-only, trial cancellation, accidental-mutation cleanup, publish and report tasks in full). Update it on EVERY agent return — context compaction will eat your memory; the README is what survives.
- When a crawl agent dies mid-section (platform session limits): `ls` its section folder to see what survived, continue inline yourself, write `raw-notes-orchestrator.md` describing exactly what's done/remaining, then dispatch a finisher agent pointing at notes + existing screenshots (it can `Read` them) to complete and write the unified spec.
- Send agents corrections mid-run via SendMessage instead of respawning.

## Mobile lane specifics

Apply the same mode and skip list. In look-only use only navigation taps, scrolling and the permitted open/close actions. Text entry, deep links, video and reinstall recovery below are full only.

- iOS: `xcrun simctl list`, `boot <udid>`, `install booted <path>.app`, `launch booted <bundle-id>`; screenshots `xcrun simctl io booted screenshot <p>.png`; video `xcrun simctl io booted recordVideo <p>.mov` (SIGINT to stop; `ffmpeg -vf "fps=10,scale=480:-1"` → gif); deep links `simctl openurl booted <scheme://…>`. Taps/swipes/text need **idb** (`idb ui tap x y`, `idb ui text "…"`) — verify installed during recon or flag setup blocker. Coordinates are POINTS; screenshots are PIXELS — divide by the device scale factor (2x/3x) before tapping.
- Android: `emulator -avd <name>`, `adb shell input tap x y` / `input text` / `input swipe`, `adb exec-out screencap -p > s.png`, `adb shell screenrecord /sdcard/f.mp4` (pull after).
- Sequential agents, same as web. Keep a `done-screens.md` checklist per section; on simulator crash: `simctl shutdown/boot`, reinstall, resume from checklist. Capture both themes where supported. Check notch/dynamic-island states where the app changes behavior.

## Coverage audit (phase 3b) — how the gaps actually hide

Observed on the reference crawl: section agents covered 13/13 sections yet still missed a whole Reports page (PDF/CSV/Scheduled exports), the dashboard's Export-Report builder dialog, project-scoped API-key/Search-Console pages (duplicates of org-settings pages with different scope), the 9-step setup checklist contents, and the "Manage Topics" manager. Pattern: **gaps cluster in app chrome and nested dialogs, not in nav sections.**

Give each screen and feature a [coverage tag](coverage.md) in addition to the feature verdict. In look-only, restrict the inventory to permitted sources. Check only safe navigation and read-only disclosures. Leave queries, settings changes, plan/billing interactions, metered actions and excluded surfaces untouched.

Audit agent prompt core: build a deduplicated feature inventory from (1) nav + sub-tabs, (2) every button/CTA/toggle/filter the specs mention, (3) the pricing feature matrix (each row is a product feature), (4) API/MCP docs. Verdict each: WALKED (exercised + evidenced) / SHALLOW (exists in a screenshot, own UI never opened) / INTENTIONALLY-SKIPPED (destructive/payment/OAuth/quota — note reason) / MISSED. "The spec says the button exists" = SHALLOW, not WALKED. Output: coverage-matrix.md + top-10 fillable gaps.

Full-mode orchestrator sweep checklist (browser): avatar menu (read hrefs via read_page — items often point to pages in NO sidebar), bell panel, ⌘K palette with a real query (note result grouping), every header action button's dialog (Generate/Export/Schedule), "Manage …" links inside filter dropdowns, setup/progress checklist popover, chat-widget launcher (open, don't message), and org-vs-project scoped route twins. Recapture formerly-empty dashboards (data latency).

## Structured records + the enhanced viewer (tree / tags / structure / links / flows)

The flat gallery is the floor, not the ceiling. The richer atlas is data-driven: every screen gets a JSON record and the viewer renders four surfaces from those records. This is what delivers a real tree, Mobbin-style indexable tags, a per-page structure read, and semantic links between pages.

**Files:** `references/schema.md` (the per-screen record shape + field rules), `references/taxonomy.md` (the controlled vocabulary — page types, flows, pattern tags, element types, link/edge types), `references/build_atlas.py` (the generator).

**Authoring is two-phase (see schema.md):**
1. Each crawl agent writes `<section>/screens.json` — one record per screenshot — filling everything it can observe directly (hierarchy, pageType, features, elements, states, first-pass tags, summary, and *intra-section* links: tab→tab `tab-switch`, row/button→modal `opens-modal`, list→detail `navigates`). IDs are `"<section>/<screenshot-stem>"` so links resolve by id.
2. One enrich agent (no browser) reads ALL sections' records + specs, normalizes tags/pageType/flows to the taxonomy (so the tag index stays coherent across sections and, later, across apps), and resolves the **cross-section links** that need the global view (a dashboard CTA into another section, an account-menu item that opens a settings page). Cross-app tag consistency is the whole point of the controlled vocab — it's what makes "show every paywall screen across every atlas" possible later.

**Backfilling an existing crawl** (specs already written, no records yet): fan out per-section agents that read the section's `spec.md` + `ls screenshots/` and extract records — the spec prose already contains the elements/states/behavior, so it's an extraction + tagging task, fast for Sonnet. Keep any hand-authored sample records as the quality bar.

**The generator** — copy `references/build_atlas.py` to `<crawl-root>/references/build_atlas.py` and run `python3 references/build_atlas.py` from the crawl root. The existing `_artifact/build_atlas.py` location also works. The script uses its parent directory's parent as ROOT. It creates `_artifact/` if absent, reads `NN-*/screens.json`, `NN-*/spec.md` and `_artifact/thumbs/<section>/<screenshot>`, and writes `_artifact/atlas.html`. Thumbnail filenames must match the records.

Two optional files live at ROOT. Only directories beginning with two digits and a hyphen are discovered.

- `sections.json` maps folder names to display titles, for example `{"01-map":"Map"}`. Other titles come from the title-cased folder suffix. To preserve custom capitalization or earlier labels, list them here.
- `extra_tabs.json` adds top-level tabs in list order, for example `[{"title":"Observations","html":"<p>Three entry points.</p>"}]`. Titles are text. Bodies render as **trusted local HTML**. Use reviewed, self-contained markup only, with no external assets, network calls or raw target HTML. Include these tabs in the privacy pass.

The viewer includes these surfaces:

- **Tree** — auto-built from `section/page/subtab/modal`, counts per node, click to filter.
- **Tag rail** — faceted: Page types / Flows / Patterns / States plus Viewport / Theme / Coverage when present, each a chip set with counts; OR within a facet, AND across facets; a search box over titles/tags/features/summary.
- **Detail sheet** — per screen: the screenshot, page type, flows, states, route, summary, features, pattern tags, an elements table, and **Links out / Reached from** (typed edges with thumbnails, clickable to jump).
- **Flows graph** — a per-flow node-link diagram (screens = nodes, `links` = edges, `back`/`related` dashed), laid out left-to-right by longest-path depth from entry screens; screens without a flow group by section.

Same self-contained rules as the gallery builder (escape `</`, ASCII-safe payloads, theme tokens, smoke-test before publishing). The generator validates records: dangling `links.to` are dropped with a warning; missing thumbs skip with a warning; nothing fails silently.
