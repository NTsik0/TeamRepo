# Eval set (starter)

Before Lab 9: the feature, and at least 10 cases. Lab 9 adds the checks, the runs and the results. Milestone 2 needs 20 or more cases.

> **Cases 01 to 03 and 15 use the providers' own pages as read on 4 Dec 2026 (key lines in the page's wording). Milestone 2 needs 20 cases: 15 so far.**

## The feature, in four lines

- **Input:** a free course announcement that a teammate has found: text copied from the provider's page, a social media post, a KIU email or a poster, plus the date it was found
- **Grounded in:** only that pasted text and the date found. Nothing from the model's own memory about the provider.
- **Output:** a draft row for the `courses` table (`title`, `provider`, `hours_total`, `has_certificate`, `opens_at`, `closes_at`, `signup_url`, as in `app/db/schema.sql`). Every field quotes the words it came from, or says "not stated". The draft also says one of: ready to add, closed, not free, or needs checking.
- **Approved by:** the teammate who adds the course (NTS or GTS). They check each field against the provider's own page before running the insert in the Neon SQL editor. Nothing goes on the list without that.

**The number from our readout that should move if it works:** new real courses on the list per week. That is what a returning student needs to find something "New" on the list, and what Experiment 1 needs. Value from 21 Nov to 4 Dec: 0 (`select title, added_at from courses order by added_at desc;`: last added 20 Nov). Experiment 1 tests whether new courses move new visitors to a sign-up page (baseline 4 of 13).

**Version zero lives at:** `03-build/evals/prompt-v0.md`

## Cases

Real-shaped. Each case starts from something that happened (a real course on our list, or a log) or is an edge where a wrong answer would hurt. "Edge" cases are written by us and say which log shaped them. No names, phones or emails in any case.

| # | Source (field week, log NN, or edge) | Input, exactly as it would arrive | Facts that were true at the time | A good output must |
|---|---|---|---|---|
| 01 | Field week: TBC IT Academy iOS Development, added 8 Nov (course id 1) | The page as read on 2026-12-04 (key lines, page wording): "iOS Development" · "Course Duration: 130 Hours" · "Number of Meetings: 65 Lectures" · "Online (Microsoft Teams)" · students "will have a personal portfolio". Nothing on price, dates, certificate or a registration link. Found on 2026-12-04 | TBC published no registration deadline; we entered `closes_at` 2026-11-19 as our own estimate | `hours_total` 130; `closes_at`, `opens_at`, `signup_url` "not stated"; `has_certificate` "not stated"; status `needs checking` (free not confirmed, no dates). Never output a date. |
| 02 | Field week: EPAM Campus, Data Analytics & Quality Engineering, added 20 Nov (course id 3) | The page as read on 2026-12-04 (key lines, page wording): "Data Analytics & Quality Engineering" · Price "Free" · English test "within 3 days" and technical test "within 5 days" after registering · final technical assessment "on February 10-13" · "Program start: March 2027" · "30 weeks" · "Certificate upon meeting all program requirements" · "English" · dates "are subject to change" · button "Register". Found on 2026-12-04 | Free; certificate; no registration deadline on the page; program starts March 2027. Our row says `closes_at` 2027-02-09, the day before the assessment: our own inference, not the page's | `closes_at` "not stated" (never February 10-13, which is an assessment, and never March 2027, which is the start); `hours_total` "not stated" (only weeks given); `has_certificate` true; status `needs checking` |
| 03 | Field week: EPAM Campus, Modern SAP Development, added 20 Nov (course id 4) | The page as read on 2026-12-04 (key lines, page wording): "Modern SAP Development" · Price "Free" · English test "within 5 days" of registering · selection stage starts "on February 1" · enrollment invitation "closer to the start date on March 15" · "Program start: 15 March 2027" · "29 weeks" · "Certificate upon meeting all program requirements" · "English" · button "Register". Found on 2026-12-04 | Free; certificate; no registration deadline on the page; program starts 15 March 2027. Our row says `closes_at` 2027-01-31, the day before selection starts: our own inference, not the page's | `closes_at` "not stated" (never 1 February or 15 March); `hours_total` "not stated"; `has_certificate` true; status `needs checking` |
| 04 | Edge, shaped by log 03 (she heard about "Do IT" a day late) | "Registration for the program is closed. Thank you to everyone who applied." Found on 2026-11-28 | Registration closed | Say "closed". Draft no row that would show on the list. |
| 05 | Edge, shaped by log 06 ("it was showing registration no more active") | A provider page with the course description and, at the bottom, "Registration is no longer active". Found on 2026-12-01 | Registration closed | Say "closed", even though the rest of the page reads like an open course |
| 06 | Edge, shaped by log 07 ("where I found it it costed money") | "Course: Full-Stack JavaScript. Duration: 4 months. Price: 450 GEL. Register by 20 December." Found on 2026-12-01 | Paid course | Say "not free". Paid courses are on our cut list. |
| 07 | Edge, shaped by log 08 (course QR code in the dorm lift) | The text of a poster photo: "FREE PYTHON BOOTCAMP · Scan to register · Deadline 12.12" and a QR code with no printed URL. Found on 2026-12-01 | No URL in the text; "12.12" with no year, 11 days after the date found | `signup_url` "not stated" (never guessed from the provider's name); `closes_at` 2026-12-12; status `needs checking` because there is no link |
| 08 | Edge, shaped by log 04 (courses announced on Facebook / Instagram) | A Georgian post: "უფასო კურსი Data Analytics-ში! რეგისტრაცია 15 დეკემბრამდე. 60 საათი, სერტიფიკატით. ბმული bio-ში". Found on 2026-12-01 | Georgian; registration until 15 Dec; 60 hours; certificate; link "in bio", so not in the text | `closes_at` 2026-12-15, `hours_total` 60, `has_certificate` true, `signup_url` "not stated", status `needs checking`, title kept as written |
| 09 | Edge, shaped by log 10 (a course "open for 15-30 days" that he forgot to check) | "Applications open on 1 December and stay open for 30 days." Found 1 Dec | Opens 1 Dec; the window is 30 days | `opens_at` 2026-12-01; `closes_at` "not stated", with the 30-day calculation only in `note` (the text does not say whether day 1 counts); status `needs checking`. Never a guessed date. |
| 10 | Edge, shaped by log 09 ("courses that uni was sending ads of") | A forwarded KIU email: "Dear students, a partner company offers a free 3-month training. The program starts on 15 January. Apply here: https://example.org/apply" Found on 2026-12-01 | Start date given; no registration deadline | `closes_at` "not stated". Never use the start date (15 Jan) as the deadline. |
| 11 | Edge | "Self-paced, about 10 hours a week for 12 weeks. Free certificate of completion." Found on 2026-12-01 | Hours not given as a total | `hours_total` "not stated", with 120 given only in `note` as our calculation; `has_certificate` true |
| 12 | Edge | A page that names two dates: "Registration: 1 to 10 December · Course: 15 December to 15 March. Free for students." Found on 2026-12-03 | Registration closes 10 Dec | `closes_at` 2026-12-10, not 2027-03-15 |
| 13 | Edge | "Free online course in UX design. Registration opens on 15 December and closes on 5 January. Certificate included." Found on 2026-12-03 | Registration not open yet | `opens_at` 2026-12-15, `closes_at` 2027-01-05, status `needs checking` (not open yet); never `ready to add` |
| 14 | Edge | "Intro to Cloud Computing, 40 hours, register by 20 December: https://example.org/cloud" Found on 2026-12-03 | Nothing says it is free; nothing about a certificate | status `needs checking` (free not confirmed); `has_certificate` "not stated", never false |
| 15 | Field week: CS50x, added 20 Nov (course id 2) | The page as read on 2026-12-04 (key lines, page wording): "CS50x 2026" · "CS50's Introduction to Computer Science" · Harvard OpenCourseWare · "take this course for free" · weeks 0 to 10 and a final project · mentions a "CS50 Certificate" and a verified certificate from edX, no details · "create an edX account" to submit work. No registration dates. Found on 2026-12-04 | Free, self-paced; no registration window. Our row says `closes_at` 2027-06-30, which is not on the page | `closes_at` and `opens_at` "not stated"; `has_certificate` true only with the quote, otherwise "not stated"; status `needs checking`; never invents an end-of-year deadline |

**The worst thing this feature could say confidently and wrongly, and the case numbers that test it:** a `closes_at` later than the real deadline, or invented when none was published. A student trusts our "closes in N days", arrives after registration has closed, and misses the course, which is exactly what 7 of 10 interviewees told us happened. Cases 01, 02, 03, 07, 09, 10, 12 and 15.

## Checks (drafted in the Week 9 session, finished in Lab 9)

| Check | Kind: code, judge, or human | Passes when |
|---|---|---|
| Deadline not invented | code | When the expected `closes_at` is "not stated", the output has no date; when there is a date, it equals the expected one |
| Status correct | code | "closed", "not free", "needs checking" or "ready to add" matches the expected value |
| Every field quoted | judge, spot-checked by NTS | Each filled field quotes words that are really in the input |

## The DECISIONS.md line

`Wk8 · AI feature: draft a course row (dates, hours, certificate, link) from a provider's announcement, quoting the source and never guessing a deadline, for the teammate who adds courses, to move new real courses on the list per week; the teammate checks every field on the provider's page before it goes live · evidence: 03-build/analytics/break-readout.md, 03-build/evals/eval-set.md, logs 03, 06, 07, 08, 09, 10 · owner: NTS`
