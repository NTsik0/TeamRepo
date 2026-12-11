# Unit economics

**Save this file as:** `04-gtm/financials/unit-economics.md`
**Filled-in example:** `Lab-10/examples/unit-economics.md` (Sakhli)

Labels used in this file: **observed** (it happened and you counted it), **decided** (you chose it), **guessed** (nobody has seen it yet).

## 1. What we believed (pause 1, pasted unchanged)

| | Our gut number |
|---|---|
| Cost to get one person using it | [GEL] |
| What they would pay per month | [GEL] |
| How many months they would stay | [months] |
| The one we were least sure of | [which, and why] |

## 2. What one active user cost us

| | Amount |
|---|---|
| Hours spent getting people to use it: [list the visits, calls, messages, setups, and who did them] | [hours] x [your hourly rate] GEL = [GEL] |
| Cash spent: [on what] | [GEL] |
| **Total** | [GEL] |
| People reached (given a working link or account): distinct `student_id` with at least one `student_opens_course_list` in PostHog, 23 Nov to 11 Dec 2026 (read 11 Dec, 16:45 Tbilisi); team devices 3f049df3 and 06b6503f excluded, and 367f47e7 (tester Gaga's PC) counted for 23 Nov and 4 Dec only, not for the team test on 7 Dec; 62085ef9 and fe932f7a did not appear; 5 field-week testers and 13 people who came through a shared link; the last real list open was on 4 Dec | 18 |
| Active users (used it for its purpose at least once): real people who opened at least one sign-up page, event `student_opens_signup_page`, counted as distinct `student_id` in Neon `signup_clicks` from 23 Nov to 11 Dec 2026 (read in Neon on 11 Dec, 16:39 Tbilisi), team and test devices 62085ef9, fe932f7a, 3f049df3, 06b6503f, 367f47e7 excluded; 14 taps from 7 people (3 field-week testers, 4 people we never contacted), the last real tap on 4 Dec | 7 |
| **Cost per active user** | [total divided by active users] GEL |

## 3. Our inputs, labelled

| Input | Value | Label | If observed: how many, and when. If guessed: why this number |
|---|---|---|---|
| Reach: new people per month | | | |
| Cost to reach one person, GEL | | | |
| Activate: share who become active | 39% | observed | 7 of 18 people reached opened at least one sign-up page, 23 Nov to 11 Dec 2026 (PostHog list opens, Neon `signup_clicks`, same devices excluded) |
| Pay: share of active users who pay | | | |
| Price per month, GEL | | | |
| Cost to serve one customer per month, GEL: [model calls, messages, hosting, your minutes] | | | |
| Leave: share of paying customers who leave each month | | | |

Guesses counted: [number] of 7.

## 4. One customer

| Result | How | Value | Label |
|---|---|---|---|
| Margin per month | price minus cost to serve | | |
| Months a customer stays | 1 divided by Leave | | |
| Lifetime value (LTV) | margin x months | | |
| Cost per paying customer (CAC) | cost to reach one, divided by (Activate x Pay) | | |
| LTV to CAC | | | |
| Payback, in months | CAC divided by margin | | |

What changed from section 1, in one sentence: [which gut number was furthest out, and by how much]

## 5. The kill assumption

| The guess | Worst value we could plausibly see | LTV to CAC then |
|---|---|---|
| | | |
| | | |
| | | |

**The business fails if:** [one sentence about a specific person doing or not doing a specific thing]
**We will know by:** [a date, or an event you can observe]
**Who finds out:** [initials]
**Our counter-move, if we have one:** [what you would change that needs no new code, and which new assumption that leaves you with]

## 6. The investor's three questions

| The cell they will push on | Our answer: "It is a guess. We find out by ___, by ___." |
|---|---|
| | |
| | |
| | |

Default alive or default dead, on today's costs and today's revenue: [one word, and the reason]
The question we could not answer in the lab: [write it, and who will find the answer]

## 7. One salary

One modest salary for a year: [GEL]. What one customer brings in a year, after the cost of serving them: [GEL]. Customers needed to pay one person: [number]. Customers like this that exist and that we can reach: [number, and how you counted].
