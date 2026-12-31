# CareerBytes

**Know what's changing. Know what to do next.**

CareerBytes is an AI-powered career intelligence platform for the Canadian job market. It turns job market news, hiring trends and skills demand into short, practical guidance.

**Live site:** https://careerbytes.ca

Founded by **Gurleen Dhallu**, talent leader and Professor at Humber Polytechnic (Interdisciplinary Perspectives on AI).

## What this repository contains
This is a public showcase with a small demo of the CareerByte format. It does not contain the website's source code, live content or user data.

| Path | Contents |
|---|---|
| `docs/case-study.md` | The problem, approach and design choices |
| `docs/signal-format.md` | The structure of a CareerByte |
| `docs/editorial-checklist.md` | Suggested checks for AI-assisted content |
| `data/sample_signals.json` | Three fictional signals |
| `tools/signals.py` | Checks, filters and displays signals |
| `tests/` | Tests for the demo |

## How a CareerByte works
```
What happened -> Why it matters -> What it means -> What to do next
```

## Try the demo
Needs Python 3.9 or later and no extra packages. From the main folder:

```bash
python tools/signals.py check
python tools/signals.py find --region Ontario --audience "New Graduates"
python tools/signals.py show sample-001
python -m unittest -v
```

A signal is complete only when it has all nine sections, a named reviewer and, if it is real, at least one source.

## Notes
- All sample signals are fictional and are not career advice.
- The demo code and documents were drafted with AI assistance (Claude), based on the CareerBytes website.
- CareerBytes name, logo and content © Career Bytes. All rights reserved.

## Contact
info@careerbytes.ca | [LinkedIn](https://www.linkedin.com/in/gurleen-dhallu-355a1829/)
