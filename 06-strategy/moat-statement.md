# Moat statement

**The rule:** three pieces of evidence from our own repo per claim. Fewer than three: "Hypothesis:" in front.

## Claim 1

**Our course drafter never invents a closing date: it quotes the provider, or says the date is not stated.** Kind: trust. The model is not the advantage; the eval set built from real provider pages is.

| # | Path or dashboard insight | What it shows, with the count |
|---|---|---|
| 1 | `03-build/evals/eval-set.md` | 21 cases, including real TBC, EPAM and Caritas pages and a Caritas form, with "a closing date that is not in the text" on the must-never-happen list |
| 2 | `03-build/evals/results/run-1.md` | Deadline not invented: 21 of 21. Link not invented: 21 of 21 |
| 3 | `03-build/evals/eval-set.md`, grading section; `DECISIONS.md`, Wk9 line | NTS and GTS agreed on 9 of 10 outputs graded by hand, and the judge agreed with us on 10 of 10. The drafter stays draft-only: a teammate checks every row before it goes live |

Label: claim. Since 29 Dec (PR #28) students can see where a date came from: each course on the live list shows "quoted from [provider]" or "no published deadline" (`app/app/course-list.tsx`, `closes_at_source` in `app/db/schema.sql`). What it does not cover yet: that students rely on those dates.

## Claim 2

**Hypothesis: courses already spread friend to friend, and our link can spread the same way.** Kind: network effect, through trust between friends.

| # | Path or dashboard insight | What it shows, with the count |
|---|---|---|
| 1 | `DECISIONS.md`, Wk7 line; `01-discovery/competitive-landscape-seed.md` | 9 of 10 students heard about the course they took through a friend |
| 2 | `03-build/analytics/break-readout.md`, section 4 | 4 of our 13 new visitors arrived through a shared link, all on 23 Nov |
| 3 | Dashboard: `student_shares_course`, team devices filtered out | 2 students shared a course 4 times, all on 23 Nov. Nobody new has opened the list since 4 Dec |

Label: hypothesis. The three pieces exist, but the last two are one day each and have not repeated.

## Every hypothesis, and how it becomes a claim

| Hypothesis | What we would need to see | Who looks | By when |
|---|---|---|---|
| Our link spreads friend to friend | In one week, at least 5 new visitors arriving through a link a student shared, not one we sent | NTS | Week 14 |
| Students rely on our dates (the part claim 1 does not cover) | Step 1 done 29 Dec: every course on the list shows "quoted from [provider]" or "no published deadline", as the Wk9 line says (PR #28). Step 2: at least 3 students who open a sign-up page say they trusted the date because it was quoted | GTS | Lab 12 |

## The question a judge will ask

"Why won't a bigger company copy this?" A big course site could copy our list in a week. Our bet is closing dates that students can rely on, checked against the provider every time (claim 1), spreading the way these courses already spread, from one friend to another (hypothesis 2).
