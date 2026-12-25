# Verification

## Verified in the draft workspace

- Six Node built-in unit tests passed: brief output, required fields, category validation, feature deduplication, safe filename, and plain-text handling.
- Static checks verify local file references and the absence of external JavaScript or form submission.

## Browser smoke test

A runnable Chromium/Playwright smoke test is included at `tests/browser_check.py`. It checks desktop and mobile widths, navigation, FAQ, form behavior, text download, reset, and absence of outgoing requests. Run it in an environment with Python Playwright and a Chromium browser installed:

```bash
python -m playwright install chromium
python tests/browser_check.py
```

Set `CHROMIUM_PATH` to an existing compatible browser binary if needed. Full browser checks were not completed in the draft workspace because no usable Chromium binary was available. Do not represent the examples as fully browser-tested or production-ready until this check passes.
