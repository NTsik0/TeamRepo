# Pattern journal · Nikoloz Tsikaridze (@NTsik0)

Same prompt every week: Where did you apply this pattern this week, where did you exercise agency beyond your assigned lane, and what did you hack together to test something faster than the plan allowed? Link the DECISIONS.md lines you drove.

## Week 1 · Act like an owner, not a role

**Where I applied it:** Nobody gave me a problem, so I started looking around me. I wrote down three things I saw myself: my friend needed C# but could not take it at KIU when he needed it, so he took an outside course; my friend Bachi and my parents in Batumi park far from home and walk about 10 minutes every time; and in villages almost every family makes wine, while restaurants buy imported wine.

**Agency beyond my lane:** The parking problem was not a guess. For an earlier software homework I asked people what their main problem was, and parking kept coming up.

**What I hacked together:** I just asked my parents and friends what annoys them every day, before we had any interview script.

**Honest note:** My first ideas were apps, not problems ("a parking app", "a subscription app"). I had to learn to write them as who / struggle / cost. File: `00-foundation/problem-pool.md` (N1 to N3).

## Week 2 · Evidence over opinion

**Where I applied it:** Guram and I became a team and put our six ideas together. When we looked at them again, most were solutions, not problems we had seen. We had not checked any of them with real people yet.

**Agency beyond my lane:** I wrote down Guram's three ideas too, so the whole pool was in one place.

**What I hacked together:** Nothing yet. We talked about the ideas but did not test anything. Files: `00-foundation/problem-pool.md`, `00-foundation/team-contract.md`.

## Week 3 · Kill your favorite idea

**Where I applied it:** We had our repo (still empty) and started brainstorming about the ideas. My favorite was village wine, but we started to not like it, because we could not find anyone interested in it. We did not drop it officially yet; that happened when we scored it in Week 4.

**Agency beyond my lane:** The professor was travelling, so nobody pushed us. I talked to a friend about courses on my own.

**What I hacked together:** Before any script, I just asked a friend about learning outside university. He told me how hard it was to find courses and that it took a lot of time. This made me take the courses problem more seriously than wine. It became our pick: `00-foundation/four-filters-scorecard.md`.

**Honest note:** We still had no hypothesis and no real interviews by the end of Week 3. This is the week we fell behind.

## Week 4 · The prototype is the conversation

**Where I applied it:** Honestly, not yet. In Week 4 we were still catching up on discovery, so we did not put anything working in front of a student. On Friday 9 October we scored our ideas with the Four Filters: wine, my favorite, got 3 of 8 because we could not reach farmers or restaurants (0 on reach); courses got 8, so we picked it and kept wine as runner-up. This was "kill your favorite idea" from Week 3, done one week late. Files: `00-foundation/four-filters-scorecard.md`, `DECISIONS.md` line 1.

**Agency beyond my lane:** I set up the whole team repo and moved our work into it. I wrote our problem hypothesis and committed it before any interview, so the commit date proves we guessed first (`01-discovery/problem-hypothesis.md`), and wrote the interview script in Georgian and English (`01-discovery/interview-script-v1.md`).

**What I hacked together:** To score "reach" I did not guess. I listed real names: Nini, Gio, Beka, Luka and Giorgi for courses; Bachi, my parents, Giorgi and Gaga for parking. The names decided the score. The first working thing I made came just after Week 4: the Google Form I use during interviews (`docs/create-interview-form.gs`), and then our prototype plan (`02-design/prototype-plan.md`).

**DECISIONS.md lines I drove:** line 1 (problem pick).

## Week 5 (so far)

**What happened:** On Monday 12 October I did my first two real interviews, with Beka and Ana. On 18 and 19 October I did five more with the new form: Nino-CS, Ana-B, Temuri, Nino-E and Cotne, plus a follow-up with Beka. Nobody said KIU was missing the skill in their own words, so our prediction is dead. What came up instead: 4 of 7 had missed a free course because they heard about it too late, often by just one day. That became our problem statement (`01-discovery/problem-statement.md`).

**Agency beyond my lane:** I wrote the synthesis, problem statement, competitive landscape and prototype plan from the logs (`01-discovery/synthesis/`, `02-design/prototype-plan.md`).

**What I hacked together:** I rebuilt the interview form with mostly closed questions and only three open ones, so a 10-minute interview still gives three exact quotes (`docs/create-interview-form-v2.gs`). Logs: `01-discovery/interview-logs/01-student-kutaisi.md` to `07-student-kutaisi.md`.

## Week 8 · Read the data before you build

*Written on 12 Dec 2026, from memory. I did not write this entry in the week it happened.*

**Things that I remember:** This week was about reading the data before building anything new. First we write what we predicted, then we check what really happened, what surprised us and what we will change. We should guess the number before opening the dashboard, so we can't fool ourselves.
The Sakhli example stayed in my head. They thought finding guests was the hard part, but guests were coming. The real problem was that hosts answered slowly, around 14 hours, and some requests got no answer at all. So before adding features, they need to ask the hosts why.
An experiment should be something that can fail. We decide what success and failure look like before starting and don't change it later.
Also, getting users is part of the product work. We can't just launch and wait, like the Color app did. Stripe founders went to people and installed it for them. Even if nobody used our product yet, that is still a result, and we need to see where people stopped.

**In our project:** Before opening the dashboard we predicted 4 sign-up page opens from real people in the field week. The real number was 13, from 7 people, and Neon matched PostHog (13 = 13). Files: `03-build/analytics/break-readout.md`, `DECISIONS.md` Wk8 lines.

## Week 9 · Test the AI feature before users do

*Written on 12 Dec 2026, from memory. I did not write this entry in the week it happened.*

**Things that I remember:** This week was about testing the AI feature before users do it. The Air Canada case stayed in my head. Their chatbot gave wrong information about a discount and the company had to pay, so we are responsible for what our AI says.
There are three levels of authority: it drafts and a person approves, it answers with a source, or it acts alone. The more it does alone, the more accurate it must be, so it's better to start with drafts.
To reduce wrong answers, we should give the model the facts it can use and let it say "I don't know". Users can also trick it with prompt injection, so its job should be narrow and the output should be checked in code.
We don't expect 100 percent. We set a target and see how we measure it. Some mistakes are okay up to a limit, but some must never happen, like promising a price or inventing a policy.
If it still fails too often, we can fix it, give it less authority or change direction.

**In our project:** Our course drafter only drafts, and a person approves. The eval set has 21 cases with the right answer beside each. In run 1 the code checks passed 21 of 21, GTS and I agreed on 9 of 10, and the judge agreed with us on 10 of 10. Then we pivoted the roadmap: every closing date has to be honest before we add more courses. Files: `03-build/evals/eval-set.md`, `03-build/reliability/slo-sheet.md`, `07-legal/privacy-notice.md`, `DECISIONS.md` Wk9 line.

## Week 10 · Money, and the bet that can kill us (7 to 13 Dec)

**Things that I remember:** This week was about money and bets that can be proven wrong. A forecast is full of guesses, so we need to know which one can kill the business.
Price is not enough, we have to look at margin, which is price minus the cost of serving a customer. MoviePass stayed in my head. A subscriber paid $9.95 a month, but three cinema visits cost about $27, so they lost money on that person.
Our own hours are also a cost when we get users, even if we don't pay ourselves.
To find the riskiest assumption, we put each guess at its worst realistic value. In the Sakhli example it was how long a host keeps paying, because if they stop after the season, the business doesn't work.
Asking people in a survey or giving it for free doesn't tell us much about price. We should test it for real.
And we shouldn't invent nice looking numbers like WeWork did, because then people stop trusting the real ones too.


**What happened:** On Monday 7 December Experiment 1 started: GTS put the two Caritas courses live at 22:34, after I gave him Neon access. On Friday 11 December, in Lab 10, we counted our first customer: 18 people reached and 7 who opened a sign-up page, from PostHog and Neon. About 5 hours of our time at 10 GEL an hour and 0 GEL cash means 7.14 GEL per active user. At 17:26 I asked five students on Instagram for the date they would pay 0.99 GEL a month for a reminder before a course closes. Four gave a date (Temuri 11 Dec, Anushki 15 to 17 Dec, BeKa 17 Dec, Leo 17 Dec). Nino-CS said not now, because she is on a course. Even with 4 of 5, one paying student costs 8.91 GEL to find and brings in 2.64 GEL, so LTV to CAC is 0.30 to 1. Files: `04-gtm/financials/unit-economics.md`, `04-gtm/pricing-test.md`, the 12-month model linked in the README.

**Agency beyond my lane:** I decided not to take the students' money and told the four the same evening that it was a price test, so they will not be charged and still get the reminders free. I merged GTS's Experiment 1 run log (PR #8) and added his test PC to the Team devices cohort, so our counts stop including him. For Milestone 2 I put the consent line from our privacy notice on the live page and added the `closes_at_source` property our SLO promised.

**What I hacked together:** I changed the price from 1.99 to 0.99 GEL and fixed the Georgian wording of the ask before I sent anything, and committed each change before the first message, so the test still counts.

**Honest note:** I did not do pause 1 of the Week 10 recording before the lab, so section 1 of our unit economics has only one gut number. Our hours are my estimate, not a log. Much of the counting and writing this week was done with AI (see `docs/ai-usage-log.md`, Wk10). The four dates came from our warmest contacts, nobody paid, and no new person has visited the site since 4 December, so Experiment 1 will probably be too small to claim anything. The investor question we could not answer: why would a student pay when they can check the provider's site for free, or ask an AI to remind them?

**DECISIONS.md lines I drove:** the Wk10 kill assumption line (cost to serve: if one student's reminders take more than about 6 minutes a month by hand, each one costs more than the 0.99 GEL they pay).
