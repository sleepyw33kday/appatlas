# Plan and verify viewports

Record a set in the briefing for each crawl. Default to **1440, 820, 390 CSS pixels** wide, each in **light and dark** when the target supports both. For a single appearance use the observed theme or `default` if unnamed. A native app uses its actual device widths in logical points or dp. Record the unit and device in the briefing.

1. In Chrome resize the window and check the content viewport with a read-only `window.innerWidth` measurement. Adjust until it matches. The outer window and the screenshot's physical pixel width can differ from the CSS width.
2. Use browser or OS color-scheme emulation when supported. Verify the actual rendered theme each time. Never toggle an app preference in look-only. A dark viewer around a light screenshot still counts as a light capture.
3. For permitted **public pages**, a headless Playwright context is an option. For example, with Python's synchronous API and a launched browser, use `browser.new_context(viewport={"width": 390, "height": 844}, color_scheme="dark")`. Open the allowed URL in that context, verify `page.evaluate("window.innerWidth")` and appearance, and apply the same terms, pacing and privacy checks before saving.
4. For each safe capture set `viewport` to the measured width and `theme` to the observed appearance. Use distinct stems such as `overview--390-dark` for filenames, IDs and corresponding thumbnails. Record the date in `capturedAt`.
5. If a minimum window size, unavailable device or fixed theme prevents a requested combination, log that combination as `unreachable` with the reason in the [coverage matrix](coverage.md). Never relabel, crop, stretch or duplicate a capture to fill it.
