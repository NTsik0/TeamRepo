# Unit economics

Labels used in this file: **observed** (it happened and you counted it), **decided** (you chose it), **guessed** (nobody has seen it yet).

## 1. What we believed (pause 1, pasted unchanged)

We did not do pause 1 before the lab. NTS gave one gut number on 11 Dec, before sections 3 to 7 were worked out. The other rows are left blank rather than written after we had seen the counts.

| | Our gut number |
|---|---|
| Cost to get one person using it | none written |
| What they would pay per month | 0.99 GEL |
| How many months they would stay | none written |
| The one we were least sure of | none written |

## 2. What one active user cost us

| | Amount |
|---|---|
| Hours spent getting people to use it: preparing the link and the messages to send (about 2 to 3 h), sending the link on 23 Nov and 4 Dec and the follow-ups (a few minutes each), and setting up the queries to count who came; NTS and GTS together, about 5 h in total, estimated by NTS on 11 Dec, not logged at the time | 5 x 10 GEL = 50 GEL |
| Cash spent: none. Neon (free plan) and PostHog (free plan) showed 0 charged on 11 Dec; Vercel on the free plan; no domain, travel or printing | 0 GEL |
| **Total** | 50 GEL |
| People reached (given a working link or account): distinct `student_id` with at least one `student_opens_course_list` in PostHog, 23 Nov to 11 Dec 2026 (read 11 Dec, 16:45 Tbilisi); team devices 3f049df3 and 06b6503f excluded, and 367f47e7 (tester Gaga's PC) counted for 23 Nov and 4 Dec only, not for the team test on 7 Dec; 62085ef9 and fe932f7a did not appear; 5 field-week testers and 13 new people (4 arrived through a shared link, the rest through a plain link: `03-build/analytics/break-readout.md`, section 4); the last real list open was on 4 Dec | 18 |
| Active users (used it for its purpose at least once): real people who opened at least one sign-up page, event `student_opens_signup_page`, counted as distinct `student_id` in Neon `signup_clicks` from 23 Nov to 11 Dec 2026 (read in Neon on 11 Dec, 16:39 Tbilisi), team and test devices 62085ef9, fe932f7a, 3f049df3, 06b6503f excluded, and the one tap from 367f47e7 in this window (the team test on 7 Dec) left out; 14 taps from 7 people (3 field-week testers, 4 people we never contacted), the last real tap on 4 Dec | 7 |
| **Cost per active user** | 50 divided by 7 = 7.14 GEL |

Counting only cash, the number is 0 GEL. That is the number we would have put on a slide, and it hides 5 hours of our time.

## 3. Our inputs, labelled

| Input | Value | Label | If observed: how many, and when. If guessed: why this number |
|---|---|---|---|
| Reach: new people per month | 18 | decided | What 5 hours of our time bought once: 18 people opened the list between 23 Nov and 4 Dec. Nobody new came from 5 to 11 Dec, so we have not shown it repeats |
| Cost to reach one person, GEL | 2.78 | observed | 50 GEL for 18 people reached, 23 Nov to 11 Dec 2026. The 5 hours are NTS's estimate, not a log |
| Activate: share who become active | 39% | observed | 7 of 18 people reached opened at least one sign-up page, 23 Nov to 11 Dec 2026 (PostHog list opens, Neon `signup_clicks`, same devices excluded) |
| Pay: share of active users who pay | 80% | observed | 4 of 5 students gave a date to pay 0.99 GEL a month, Fri 11 Dec 2026 (`04-gtm/pricing-test.md`). Dates, not payments: we told them it was a test and collected nothing. The five are our warmest contacts, not a random sample |
| Price per month, GEL | 0.99 | decided | A reminder before a course on our list closes, sent to the student. NTS set it at 0.99 on 11 Dec (changed from 1.99 before any ask), the same as his gut number. Nobody has paid it |
| Cost to serve one customer per month, GEL: hosting 0 GEL on free plans, no model calls, about 2 minutes of our time to send the reminder by hand at 10 GEL an hour | 0.33 | guessed | Not measured over a month; nobody has been sent a paid reminder yet |
| Leave: share of paying customers who leave each month | 25% | guessed | A student needs reminders while choosing a course: we guess about one semester, 4 months. Nobody has paid, so nothing is observed |

Guesses counted: 2 of 7. Two more, Reach and Price, are decisions nobody has tested, and Pay is observed only from dates promised by 5 people who know us.

## 4. One customer

| Result | How | Value | Label |
|---|---|---|---|
| Margin per month | 0.99 minus 0.33 | 0.66 GEL | guessed |
| Months a customer stays | 1 divided by 0.25 | 4 | guessed |
| Lifetime value (LTV) | 0.66 x 4 | 2.64 GEL | guessed |
| Cost per paying customer (CAC) | 2.78 divided by (0.39 x 0.80) | 8.91 GEL | observed (from dates promised, not payments) |
| LTV to CAC | 2.64 divided by 8.91 | 0.30 to 1 | guessed |
| Payback, in months | 8.91 divided by 0.66 | 13.5 | guessed |

What changed from section 1, in one sentence: our one gut number, 0.99 GEL a month, is the price four students gave a date to pay, but the number nobody guessed is what one paying student costs to find, 8.91 GEL, more than three times the 2.64 GEL that student brings in over 4 months.

## 5. The kill assumption

The base case is still under 1 to 1: on these numbers we lose about 6 GEL on every paying student. Pay is no longer a guess (section 3), so two guesses are left. Each is set to its worst plausible value on its own, in column E of the model.

| The guess | Worst value we could plausibly see | LTV to CAC then |
|---|---|---|
| Cost to serve one customer | 1.00 GEL a month, 6 minutes of our time | below 0 to 1: serving a student costs more than the 0.99 GEL they pay |
| Leave | 50 percent a month: a student pays for one registration window, about 2 months, then stops | 0.15 to 1 |

**The business fails if:** serving one paying student costs us more than the 0.99 GEL they pay: more than about 6 minutes of our time a month to send their reminders by hand.
**We will know by:** Sun 3 Jan 2027, when the first reminders go out by hand, 3 days before the Caritas courses close on 6 Jan; NTS times each one.
**Who finds out:** NTS
**Our counter-move, if we have one:** sell to the course providers instead of the students. EPAM Campus, Caritas Georgia and TBC IT Academy want students to register before their deadline, and every student we send to a provider's sign-up page is already counted in `signup_clicks`. No new code, and no reminder to send by hand per student. The assumption it leaves us with: a provider will pay per student we send to its sign-up page.

## 6. The investor's three questions

| The cell they will push on | Our answer: "It is a guess. We find out by ___, by ___." |
|---|---|
| Pay, 80 percent | It is observed, but thin: 4 of 5 of our warmest contacts gave a date, and nobody paid, because we told them it was a test. We find out whether strangers pay by asking five people from logs 01 to 10 with the same words and collecting the money, by Lab 12. |
| Leave, 25 percent a month | It is a guess. Nobody has paid yet, and Nino-CS said "not now" because she is on a course. We find out by counting how many students still want reminders a month after their first one, by the end of January. |
| Cost to serve, 0.33 GEL | It is a guess. We find out by timing every reminder we send by hand, starting with the Caritas reminders on 3 Jan. |

Default alive or default dead, on today's costs and today's revenue: dead. Revenue is 0 GEL. We are alive in cash only because Neon, PostHog and Vercel are free and our time is unpaid; at 50 GEL of our time a month to reach 18 people, the model's running total is 466 GEL down after twelve months and never turns upward.
The question we could not answer in the lab: why would a student pay when they can check the provider's site for free, or use AI to send them a notification? NTS and GTS will find the answer.

## 7. One salary

One modest salary for a year: 22,692 GEL, the average monthly salary in Georgia after income tax, 1,891 GEL (Geostat, Q1 2026, reported by BM.ge), times 12. What one customer brings in a year, after the cost of serving them: 0.66 x 12 = 7.92 GEL. Customers needed to pay one person: 2,866. Customers like this that exist and that we can reach: KIU has 1,500+ students (Wikipedia, read 11 Dec 2026); at 39 percent active and 80 percent paying, all 1,500 would give about 468 paying students. One salary needs about six universities the size of KIU, every student in each of them reached, so students paying 0.99 GEL is not a business on its own.
