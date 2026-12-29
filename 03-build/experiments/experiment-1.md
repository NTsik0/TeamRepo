# Experiment 1

Written before the first day, then frozen. The commit that adds this file is the freeze: after it, only the run log and the result section change.

**The drop this is about:** between opening the list and opening a sign-up page, for new visitors: 13 to 4, 23 Nov to 4 Dec.

**Baseline, measured before any change:** 4 of 13 new people who opened the list reached a sign-up page between 23 Nov and 4 Dec. During that time the list held the same 3 courses (CS50x, EPAM Data Analytics & QE, EPAM Modern SAP Development); the last one was added on 20 Nov. Read in PostHog Activity (`student_opens_course_list` and `student_opens_signup_page`, internal filter on) and in `signup_clicks` (13 = 13; query in the readout, section 1).

## The bet

| Part | Ours |
|---|---|
| Hypothesis | New visitors leave without opening a sign-up page because none of the 3 courses that have been on the list since 20 Nov fits them. |
| Change | On day 1, GTS adds the 2 free Caritas Georgia courses he found, by hand in Neon, after checking each one's registration form is open. For 7 days, GTS adds any other real course that opens, checked the same way. No code changes. |
| Metric | Of the first 10 new people (not the 5 testers, not Team devices) whose first `student_opens_course_list` falls inside the 7 days: how many also have a `student_opens_signup_page` inside the 7 days. Read in PostHog Activity, internal filter on, and cross-checked in `signup_clicks`: `select count(distinct student_id) from signup_clicks where clicked_at >= '2026-12-05' and clicked_at < '2026-12-12' and student_id in (<the 10 ids>);` (Tbilisi midnight is 20:00 UTC the day before; use the same window in PostHog) |
| Success threshold | 5 or more of the first 10 new visitors reach a sign-up page. |
| Failure threshold | 2 or fewer of the first 10 (at or below the baseline of 4 of 13). |
| Decision rule | Success: a weekly "add courses" story goes into every sprint, and the AI course drafter (`03-build/evals/`) is worth building. Failure: the hypothesis is not supported (this does not prove the courses play no part). NTS asks 2 of them, through whoever sent them the link, what they expected to find, and logs the answers. Fewer than 10 new visitors in 7 days: run 7 more days and claim nothing. 3 or 4 of 10: no claim; run 7 more days with whatever new courses open. |

**Who runs it:** GTS adds the courses and keeps the run log; NTS reads the metric on day 7 · **Starts:** Sat 5 Dec 2026 · **Ends:** Fri 11 Dec 2026

**What we will not change while it runs:** the app code, the course card, the list's wording, the share button. Messages to new people continue as planned in the readout (section 8), with the same text and no mention of the new courses. We will not post the link anywhere new, so the only change new visitors see is the courses.

**What we already suspect:** on 4 Dec, 3 of 5 new people reached a sign-up page and CS50x took 4 of the 8 taps. So the old list does work for some visitors. If they came from one group that already wanted CS50x, the baseline is noisy, and 10 visitors may not be enough to tell.

## Run log

One line each day it runs: what happened, and any case that did not follow the plan.

- Day 1 — Sat 5 Dec 2026 · GTS · Missed the scheduled registration check and course insertion. No courses added by GTS. This was a deviation from the experiment plan. (written on 7 Dec 2026)
- Day 2 — Sun 6 Dec 2026 · GTS · Missed the daily course check. No courses added by GTS, and no registration status verified that day. (written on 7 Dec 2026)
- Day 3 — Mon 7 Dec 2026 · GTS · Initially blocked by missing Neon access. NTS granted access later that evening. Added Caritas Web Programming (ვებ – პროგრამირება, ID 5) and Game Development (თამაშების პროგრამირება, ID 6) to production Neon at 22:34:11 Tbilisi time (18:34:11 UTC). The registration form loaded and stated that applications close on 2027-01-06. Both courses appeared at the top of the live website with "Closes in 30 days (6 Jan)". The Web Programming sign-up redirect opened the correct registration form. The opening date was recorded as 2026-12-04 (first day seen open). Certificate not stated by Caritas; card shows No until confirmed. Total hours were not stated and were stored as NULL. Titles were copied from the registration form because the individual course pages redirected to a login page. No application code was changed.
- 7 Dec 2026, 22:24 Tbilisi · GTS · Watch-check test activity from PC Firefox (`06b6503f…`). Four sign-up taps were recorded before the Caritas courses went live. These are team test taps, not real visitor activity.
- 7 Dec 2026, 22:46 Tbilisi · GTS · Share test from PC Chrome (`367f47e7…`). The previously missing `student_shares_course` event was recorded successfully and verified in PostHog Activity.
- Team device exclusion · Both PC browser IDs (`06b6503f…` and `367f47e7…`) were initially identified for exclusion. Confirmation of the cohort update was pending. See the NTS entry on 11 Dec for the confirmed exclusion method. Future tests will use only registered team devices.
- Day 4 — Tue 8 Dec 2026 · GTS · No courses added by GTS. The daily registration check was not performed. (written on 13 Dec 2026)
- Day 5 — Wed 9 Dec 2026 · GTS · No courses added by GTS. Registration status was not verified. (written on 13 Dec 2026)
- Day 6 — Thu 10 Dec 2026 · GTS · No courses added by GTS. The daily registration check was not performed. (written on 13 Dec 2026)
- Day 7 — Fri 11 Dec 2026 · GTS · No courses added by GTS. Registration status was not checked by GTS. (written on 13 Dec 2026)
- 11 Dec 2026, about 23:40 Tbilisi · NTS · Recorded deviation: the consent line from `07-legal/privacy-notice.md` was added under the list (one sentence in small text with a link; the list, the cards and the sign-up journey are unchanged). It was planned for 9 Dec. Same day: `06b6503f…` added to the PostHog Team devices cohort. `367f47e7…` stays out of the cohort because it is tester Gaga's PC (visits on 20 Nov, 23 Nov and 4 Dec); its team test activity on 7 Dec is excluded by hand.
- 11 Dec 2026, about 23:40 Tbilisi · NTS · Recorded deviation: column `courses.closes_at_source` added on the live database and sent as a property on `student_opens_signup_page` (for the SLO). Nothing a student sees changed.
- Day 8 — Sat 12 Dec 2026 · GTS · No courses added by GTS. Registration status was not verified. (written on 13 Dec 2026)
- Day 9 — Sun 13 Dec 2026 · GTS · Updated the experiment run log with the missing daily entries. No new courses added or registration checks performed by GTS as of this entry. (written on 13 Dec 2026)

**Experiment window adjustment:** Following NTS's instruction, because no courses were added before the evening of 7 Dec, the revised seven-day calendar window is 7–13 Dec 2026, with the result read on 14 Dec 2026. The courses were inserted at 22:34:11 Tbilisi time on 7 Dec. Visitors arriving before the insertion must not be treated as exposed to the intervention. NTS should use matching post-intervention time boundaries in PostHog and Neon and exclude team test activity when calculating the result.

## Result (filled in when it ends, not before)

**Stopped on 26 Dec 2026. No claim.**

| Window (after the courses went live, 7 Dec 22:34 Tbilisi) | New real people who opened the list | Of them, opened a sign-up page |
|---|---|---|
| 7 to 13 Dec (the planned 7 days) | 0 | 0 |
| 14 to 20 Dec (the 7 more days the rule asks for) | 0 | 0 |

Read in PostHog on 25 Dec with the internal filter on (Team devices cohort excluded). The only activity in those two weeks was team testing: `367f47e7…` on 7 Dec (team test, excluded by hand, see the run log) and `daae8b79…` on 13 Dec (team device).

Against the decision rule: fewer than 10 new visitors in 7 days, so "run 7 more days and claim nothing". We did, and the extra week also had 0. The hypothesis is neither supported nor rejected.

Why: the experiment changed the courses but sent nobody new to see them. As planned, we posted the link nowhere new, and no new messages went out after 4 Dec, so the list had no new visitors to test on. Also, GTS added the courses on day 3, not day 1, and did not do the daily course check after that (run log).

What we keep: the 2 Caritas courses stay on the list (they close on 6 Jan). What we would do differently: run the next test only together with a planned way to bring at least 10 new people in, such as the launch video (`05-fundraising/launch-video.md`).