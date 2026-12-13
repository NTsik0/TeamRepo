\# Pattern journal · Guram Tsiklauri (@Gaaa-3)



\## Week 8 · Read the data before you build



\*Written on 13 Dec 2026, from memory\*



\*\*Where I applied it:\*\* Our team predicted 4 sign-up page opens from real users, but the actual number was 13 from 7 people. PostHog and Neon matched (13 = 13). NTS collected these numbers. The biggest drop for new visitors was between opening the course list and opening a sign-up page (13 to 4). This made me understand why we should investigate user behaviour before building more features.



\*\*Agency beyond my lane:\*\* I reviewed the experiment plan, evaluation cases and prompt rules. I found two free Caritas Georgia courses: Web Programming and Game Development. I checked their registration form and shared the information with NTS. I also sent the product link to Gio-2 and Niko.



\*\*What I hacked together:\*\* Instead of waiting for an automated course extraction feature, I manually searched for real courses and checked the provider's registration form.



\*\*Honest note:\*\* The exact registration opening date was not confirmed. Finding the courses did not mean that our experiment had already succeeded.



\*\*DECISIONS.md:\*\* I contributed to the work supporting the Wk8 field-week read and AI feature decisions, owned by NTS.



\*\*Evidence:\*\* `03-build/analytics/break-readout.md`, `03-build/experiments/experiment-1.md`, `docs/ai-usage-log.md`.



\## Week 9 · Test the AI feature before users do



\*Written on 13 Dec 2026, from memory\*



\*\*Where I applied it:\*\* We evaluated our AI course drafter against 21 cases. The important checks were whether it invented registration deadlines, invented links or returned an incorrect status. All 21 cases passed these three code checks.



\*\*Agency beyond my lane:\*\* I contributed to reviewing the evaluation outputs and grading criteria. The evaluation report records agreement on 9 of 10 outputs between NTS and GTS.



\*\*What I hacked together:\*\* We used a small evaluation set, automated code checks and a judge rubric instead of waiting for a fully implemented AI feature. This allowed us to identify problems before students could be affected.



\*\*Honest note:\*\* AI assistance was used during my evaluation work. Passing automated checks does not mean that every extracted field is correct. The drafter should remain draft-only, with a teammate checking every field before publication.



\*\*DECISIONS.md:\*\* I contributed to the evidence supporting the Wk9 roadmap pivot, owned by NTS: make course closing dates reliable before expanding the course list.



\*\*Evidence:\*\* `03-build/evals/eval-set.md`, `03-build/evals/results/run-1.md`, `03-build/reliability/slo-sheet.md`, `07-legal/privacy-notice.md`.



\## Week 10 · Money, and the bet that can kill us



\*Written on 13 Dec 2026\*



\*\*Where I applied it:\*\* Our product needs to provide value without costing more to operate than customers are willing to pay. The team's pricing test showed that four of five students gave a date when they would pay 0.99 GEL per month. However, these were stated dates, not actual payments. NTS's financial model estimated an LTV-to-CAC ratio of 0.30 to 1, which shows that willingness to pay alone does not make a business sustainable.



\*\*Agency beyond my lane:\*\* On 7 December, after receiving Neon access, I manually added two Caritas Georgia courses to the production database. I checked that they appeared on the live website and verified the registration redirect. I also tested the sign-up and share events and documented the team activity so it could be excluded from the experiment.



\*\*What I hacked together:\*\* I added the courses directly through Neon rather than waiting for the AI course drafter. This allowed us to start testing the hypothesis without implementing another feature.



\*\*Honest note:\*\* I missed the original experiment start and did not maintain the daily run log on schedule. The revised experiment window was 7–13 December. On 13 December, I added the missing daily entries, opened a pull request and submitted my Milestone 2 form. The experiment result remains pending the December 14 readout. The pricing test and financial calculations were carried out by NTS, not by me.



\*\*DECISIONS.md:\*\* The Wk10 kill assumption, owned by NTS, is that serving one paying student must not cost more than the 0.99 GEL monthly price. My contribution was the manual course experiment and its documentation, not the pricing calculations.



\*\*Evidence:\*\* `03-build/experiments/experiment-1.md`, `04-gtm/financials/unit-economics.md`, `04-gtm/pricing-test.md`, PR #24.



\*\*AI disclosure:\*\* ChatGPT helped me structure and draft these journal entries using our repository records and previous work. The personal activities and reflections must be checked by me before submission.

