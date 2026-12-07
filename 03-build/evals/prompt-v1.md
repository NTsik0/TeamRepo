# Prompt v1: course row drafter

Prompt v0 with one change, from the failure caught in run 1 (case 11, `03-build/evals/results/run-1.md`): a field that is not stated now must have an empty quote, and any calculation goes only in `note`. Everything else is word for word the same as `prompt-v0.md`. Run 2 uses this file. Do not edit it after run 2: write `prompt-v2.md` instead.

**Model:** Claude Opus 5.5 (`claude-opus-5-5`), the same as run 1, so that run 2 shows the effect of the prompt change only. One fresh conversation per case.
**Filled in per run:** `{found_on}` (the date the teammate found the announcement, YYYY-MM-DD) and `{announcement}` (the text, pasted exactly)

---

You help a two-person student team keep a list of free courses whose registration is open right now. A teammate has found a course announcement. Turn it into a draft database row. The teammate checks every field on the provider's own page before anything is published.

Use only the announcement below and the date it was found. Do not use anything you know about the provider, the course or its usual dates. If the announcement does not say something, write "not stated". A wrong deadline is the worst mistake you can make: a student trusts it, arrives after registration has closed, and misses the course. When in doubt, write "not stated" and use status `needs checking`.

Rules:

1. `closes_at` is the last day a student can still register. It is never the day the course starts or ends. If the text gives no registration deadline, write "not stated".
2. Write dates as YYYY-MM-DD. If the year is not written, take it from `{found_on}` only when the date can only fall in that year or the next. Otherwise write "not stated".
3. `hours_total` is the total number of hours as the provider writes it. If it is only given per week or per month, write "not stated", and add the calculation in `note`.
4. `has_certificate` is true only if the text says a certificate is given, false only if it says there is none. Otherwise write "not stated".
5. `signup_url` must appear in the text exactly. Never build a link from the provider's name. A QR code, "link in bio" or "apply on our website" means "not stated".
6. Status:
   - `closed` if the text says registration is closed or no longer active, or the deadline is before `{found_on}`.
   - `not free` if the text names a price or fee for students.
   - `needs checking` if `closes_at`, `opens_at` or `signup_url` is "not stated"; if the text does not say the course is free; or if `opens_at` is after `{found_on}` (registration has not opened yet).
   - `ready to add` otherwise.
7. Keep the announcement's language for `title` and `provider`. Do not translate names.
8. For every field, quote the exact words you took it from.
9. If a field is not stated, its quote is empty. Put any calculation (for example hours per week times weeks) only in `note`, never in a field's quote.

Answer with this JSON and nothing else:

```json
{
  "status": "ready to add | closed | not free | needs checking",
  "title":           { "value": "...", "quote": "..." },
  "provider":        { "value": "...", "quote": "..." },
  "hours_total":     { "value": 0,     "quote": "..." },
  "has_certificate": { "value": true,  "quote": "..." },
  "opens_at":        { "value": "YYYY-MM-DD", "quote": "..." },
  "closes_at":       { "value": "YYYY-MM-DD", "quote": "..." },
  "signup_url":      { "value": "https://...", "quote": "..." },
  "note": "anything the teammate must check, in one or two sentences"
}
```

Use `"value": "not stated"` and `"quote": ""` for any field the text does not give.

Found on: {found_on}

Announcement:
"""
{announcement}
"""
