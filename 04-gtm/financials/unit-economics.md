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
| People reached (given a working link or account): distinct `student_id` with at least one `student_opens_course_list` in PostHog, 23 Nov to 11 Dec 2026 (read 11 Dec, 16:45 Tbilisi); team devices 3f049df3 and 06b6503f excluded, and 367f47e7 (tester Gaga's PC) counted for 23 Nov and 4 Dec only, not for the team test on 7 Dec; 62085ef9 and fe932f7a did not appear; 5 field-week testers and 13 people who came through a shared link; the last real list open was on 4 Dec | 18 |
| Active users (used it for its purpose at least once): real people who opened at least one sign-up page, event `student_opens_signup_page`, counted as distinct `student_id` in Neon `signup_clicks` from 23 Nov to 11 Dec 2026 (read in Neon on 11 Dec, 16:39 Tbilisi), team and test devices 62085ef9, fe932f7a, 3f049df3, 06b6503f excluded, and the one tap from 367f47e7 in this window (the team test on 7 Dec) left out; 14 taps from 7 people (3 field-week testers, 4 people we never contacted), the last real tap on 4 Dec | 7 |
| **Cost per active user** | 50 divided by 7 = 7.14 GEL |

Counting only cash, the number is 0 GEL. That is the number we would have put on a slide, and it hides 5 hours of our time.

## 3. Our inputs, labelled

| Input | Value | Label | If observed: how many, and when. If guessed: why this number |
|---|---|---|---|
| Reach: new people per month | 18 | decided | What 5 hours of our time bought once: 18 people opened the list between 23 Nov and 4 Dec. Nobody new came from 5 to 11 Dec, so we have not shown it repeats |
| Cost to reach one person, GEL | 2.78 | observed | 50 GEL for 18 people reached, 23 Nov to 11 Dec 2026. The 5 hours are NTS's estimate, not a log |
| Activate: share who become active | 39% | observed | 7 of 18 people reached opened at least one sign-up page, 23 Nov to 11 Dec 2026 (PostHog list opens, Neon `signup_clicks`, same devices excluded) |
| Pay: share of active users who pay | 20% | guessed | Nobody has been asked to pay. 1 in 5 is a hope; `04-gtm/pricing-test.md` asks 5 students this week |
| Price per month, GEL | 0.99 | decided | A reminder before a course on our list closes, sent to the student. NTS set it at 0.99 on 11 Dec (changed from 1.99 before any ask), the same as his gut number. Nobody has paid it |
| Cost to serve one customer per month, GEL: hosting 0 GEL on free plans, no model calls, about 2 minutes of our time to send the reminder by hand at 10 GEL an hour | 0.33 | guessed | Not measured over a month; nobody has been sent a paid reminder yet |
| Leave: share of paying customers who leave each month | 25% | guessed | A student needs reminders while choosing a course: we guess about one semester, 4 months. Nobody has paid, so nothing is observed |

Guesses counted: 3 of 7. Two more, Reach and Price, are decisions nobody has tested.

## 4. One customer

| Result | How | Value | Label |
|---|---|---|---|
| Margin per month | 0.99 minus 0.33 | 0.66 GEL | guessed |
| Months a customer stays | 1 divided by 0.25 | 4 | guessed |
| Lifetime value (LTV) | 0.66 x 4 | 2.64 GEL | guessed |
| Cost per paying customer (CAC) | 2.78 divided by (0.39 x 0.20) | 35.64 GEL | guessed (the 0.20) |
| LTV to CAC | 2.64 divided by 35.64 | 0.07 to 1 | guessed |
| Payback, in months | 35.64 divided by 0.66 | 54 | guessed |

What changed from section 1, in one sentence: our one gut number, 0.99 GEL a month, is the price we now test, but the number nobody guessed is what one paying student costs to find, 35.64 GEL, more than thirteen times the 2.64 GEL that student brings in over 4 months.

## 5. The kill assumption

The base case is already under 1 to 1: on these numbers we lose about 33 GEL on every paying student. Each guess below is set to its worst plausible value on its own, in column E of the model.

| The guess | Worst value we could plausibly see | LTV to CAC then |
|---|---|---|
| Pay: share of active students who pay | 5 percent, 1 in 20 | 0.02 to 1 |
| Cost to serve one customer | 1.00 GEL a month, 6 minutes of our time | below 0 to 1: serving a student costs more than the 0.99 GEL they pay |
| Leave | 50 percent a month: a student pays for one registration window, about 2 months, then stops | 0.04 to 1 |

**The business fails if:** serving one paying student costs us more than the 0.99 GEL they pay: more than about 6 minutes of our time a month to send their reminders by hand.
**We will know by:** Sun 3 Jan 2027, when the first reminders go out by hand, 3 days before the Caritas courses close on 6 Jan; NTS times each one.
**Who finds out:** NTS
**Our counter-move, if we have one:** sell to the course providers instead of the students. EPAM Campus, Caritas Georgia and TBC IT Academy want students to register before their deadline, and every student we send to a provider's sign-up page is already counted in `signup_clicks`. No new code, and no reminder to send by hand per student. The assumption it leaves us with: a provider will pay per student we send to its sign-up page.

Pay is the next guess down (0.02 to 1). The pricing test in `04-gtm/pricing-test.md` checks it by Fri 18 Dec.

## 6. The investor's three questions

| The cell they will push on | Our answer: "It is a guess. We find out by ___, by ___." |
|---|---|
| Pay, 20 percent | It is a guess. Nobody has been asked. We find out by asking 5 named students for the date they will pay 0.99 GEL, by Fri 18 Dec. |
| Leave, 25 percent a month | It is a guess. Nobody has paid yet. We find out by counting how many students who pay for their first month pay again for the second, by the end of January. |
| Cost to serve, 0.33 GEL | It is a guess. We find out by timing every reminder we send by hand, starting with the Caritas reminders on 3 Jan. |

Default alive or default dead, on today's costs and today's revenue: dead. Revenue is 0 GEL. We are alive in cash only because Neon, PostHog and Vercel are free and our time is unpaid; at 50 GEL of our time a month to reach 18 people, the model's running total is 567 GEL down after twelve months and never turns upward.
The question we could not answer in the lab: [written after the investor round, with who will find the answer]

## 7. One salary

One modest salary for a year: 22,692 GEL, the average monthly salary in Georgia after income tax, 1,891 GEL (Geostat, Q1 2026, reported by BM.ge), times 12. What one customer brings in a year, after the cost of serving them: 0.66 x 12 = 7.92 GEL. Customers needed to pay one person: 2,866. Customers like this that exist and that we can reach: KIU has 1,500+ students (Wikipedia, read 11 Dec 2026); at 39 percent active and 20 percent paying, all 1,500 would give about 117 paying students. One salary needs about 25 universities the size of KIU, every student in each of them reached, so students paying 0.99 GEL is not a business on its own.
