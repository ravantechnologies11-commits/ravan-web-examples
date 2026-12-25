# Ravan Technologies — Web Engineering Examples

**From Thought to Reality.**

Two original, lightweight demonstrations of practical web engineering. These examples were created for the public showcase and use only fictional demonstration content. They are not extracts from any private Ravan product or production repository.

| Demo | Description |
| --- | --- |
| [Business Site](business-site/index.html) | Responsive service-business landing page with a mobile navigation menu and accessible FAQ |
| [Brief Builder](brief-builder/index.html) | Browser-only project brief generator with validation and local text export |

## Run locally

No package installation, account, credentials, API keys or backend are required.

```bash
python3 -m http.server 8080
```

Open http://localhost:8080 and choose a demonstration. The forms do not send data or contact anyone. The brief builder downloads a text file locally.

## Verification

Run the static checks:

```bash
node --test tests/brief.test.mjs
```

See [TESTING.md](TESTING.md) for browser verification. All example names, project estimates and descriptions in these demos are illustrative and are not actual Ravan client work or quotations.

Official company information: [Ravan Technologies](https://www.ravantechnologies.in/).
