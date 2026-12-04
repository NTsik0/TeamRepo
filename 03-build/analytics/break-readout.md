# Field-week readout

What real people did from Mon 23 Nov, when the link went out, to Fri 4 Dec. Counts only, no percentages. Read by NTS in PostHog Activity and the Neon SQL editor on 4 Dec, with the internal filter on ("User not in Team devices").

**Our state:** A: real people used it. All 5 field-week students opened the live list, 3 of them reached a sign-up page, and 13 people we never contacted opened it too.

## 1. Is it real?

| Source | Count of `student_opens_signup_page` | Window | How it was counted |
|---|---|---|---|
| PostHog | 13 | 23 Nov 2026 00:00 UTC to 4 Dec 2026 ~17:40 UTC | Activity, event `student_opens_signup_page`, "Filter out internal and test users" on, every row read by hand |
| Database | 13 | same | `select count(*) from signup_clicks where clicked_at >= '2026-11-23' and student_id not like '62085ef9%' and student_id not like 'fe932f7a%' and student_id not like '3f049df3%';` |

**Match:** yes, 13 = 13. Checked by NTS.

**A correction to `sprint-2.md`:** the whole table holds 34 rows. That is the gate reconcile's 21 plus these 13. So the 21 was counted after GTS's two walk taps (23 Nov 16:08 and 16:09 UTC) and before the testers' taps that evening. The Fri 27 Nov dashboard line says "21 signup_clicks", but by then the table held 26 rows (21 + 4 on 23 Nov + 1 on 24 Nov).

## 2. Prediction against reality

**Our prediction, pasted from `sprint-2.md` exactly as committed:** By Lab 8: 4 `student_opens_signup_page` events from real people, not our team, counted from 23 Nov, when the link goes out. Also: 3 of the 5 come back on a later day than their test session (`student_returns_to_course_list` from their PostHog IDs). We are wrong if: fewer than 3 `student_opens_signup_page` events from real people between 23 Nov and Lab 8.

| What we predicted | Predicted | Real |
|---|---|---|
| `student_opens_signup_page` from real people since 23 Nov | 4 | 13 events, from 7 people |
| Field-week students back on a later day than their test session | 3 of 5 | All 5 opened it on 23 Nov, minutes after our message. On Fri 4 Dec, 3 of 5 (BeKa, Anushki, Gaga) came back again, 11 days later. We sent them nothing that day, and no course had been added since 20 Nov. |

**Did "we are wrong if" fire?** No. There were 13 events; the threshold was 3.

## 3. Where people stop

Real people only: the 5 field-week testers plus everyone new, with the Team devices filter on.

| Journey step (event name, pasted) | Count, real people only, 23 Nov to 4 Dec |
|---|---|
| `student_opens_course_list` | 18 people: 5 testers, 13 new |
| `student_opens_course_card` | 9 people: 4 testers (Leo, BeKa, Anushki, Gaga) and 5 new (`dc0a4e90`, `5010bd73`, `a9d7347e`, `ce900232`, `c8076348`). Two people reached a sign-up page with no card event (`d95ceee8` on 24 Nov, `7ef69825` on 4 Dec); they probably opened a direct sign-up link. |
| `student_opens_signup_page` ★ | 7 people, 13 events: 3 testers (Leo, BeKa, Anushki) and 4 new (`d95ceee8`, `ce900232`, `7ef69825`, `c8076348`) |
| `student_shares_course` | 2 people, 4 events, all on 23 Nov (BeKa 3, Anushki 1) |
| Came back on a later day with no message from us | 3 testers, on 4 Dec |

**Widest drop:** between opening the list and opening a sign-up page, for new people: 13 to 4. Most of it comes before any card: 13 new people opened the list, 5 opened a card. Among testers it was 5 to 3.

## 4. Who is standing at the drop

**The actor:** a new visitor who arrives through someone else's link and has never seen a test session. They land on the same three courses that have been on the list since 20 Nov (`select title, added_at from courses order by added_at desc;`: last course added 20 Nov 13:42 UTC).

| Day | New people who opened the list | How they arrived (from the page URL) | Reached a sign-up page |
|---|---|---|---|
| 23 Nov | 4 (`3f197785`, `c14cabe9`, `46566daf`, `e687eea6`) | 3 through a shared `?src=friend` link opened inside Facebook, Instagram or Messenger (`fbclid`); 1 through a shared link | 0 |
| 24 Nov | 2 (`dc0a4e90`, `d95ceee8`) | Plain link | 1 (`d95ceee8`, Modern SAP Development) |
| 27 Nov | 2 (`5010bd73`, `a9d7347e`) | Plain link | 0 |
| 4 Dec | 5 (`ce900232`, `7ef69825`, `c8076348`, `925bc01f`, `e26dfc8d`) | 2 through a plain link opened inside Facebook, Instagram or Messenger (`fbclid`), the same minute BeKa arrived; 3 through a plain link | 3 (`ce900232`, `7ef69825`, `c8076348`) |

**One count that sizes the drop, and where it came from:** 4 of 13 new people reached a sign-up page. On 4 Dec, 8 sign-up taps came in 21 minutes (21:01 to 21:22 Tbilisi): CS50x 4, Data Analytics & QE 3, Modern SAP Development 1. From `select clicked_at, course_id, student_id from signup_clicks order by clicked_at desc limit 15;`.

## 5. What the data refuses to say

| Question | Who we ask (code name) | Asked by, and by when |
|---|---|---|
| What made you open the list again on 4 Dec? Did you post the link anywhere that day? | BeKa | NTS, done: log 11. "ახალი კურსების ნახვა მინდოდა, კარგი კურსები იყო წინაზე და დამაინტერესა" ("I wanted to see new courses; last time there were good courses and it got me interested.") He did not say whether he posted the link. |
| Did you register for the EPAM course you opened on 23 Nov and again on 4 Dec? We cannot see past the redirect. | Anushki | NTS, done: log 14. First she said she needs new knowledge for work and will "soon choose a course with your help". Asked again: "კიკი დავრეგისტრირდი არაფერმა შემაფერხა" ("Yes, yes, I registered, nothing held me back.") Which of the two EPAM courses is not yet known. |
| You came back on 4 Dec and looked, but opened no sign-up page. What were you looking for? | Gaga | NTS, done: log 12. "თიბისის კურსებზე ჩავწერე და მაინტერესებდა ჰარვარდის კურსიც ხომარ ამეღო" ("I signed up for TBC courses and was wondering whether I should take the Harvard course too.") |

Also asked on 4 Dec: Leo, log 13 ("კი დავიწყე ჯერჯერობით მომწონს", "Yes, I started; so far I like it": the first student who says he started a course after opening its sign-up page from our list), Nino-CS, log 15 (interested in CS50x and its deadline, a date we cannot back up from Harvard's page), and Temuri, log 16 (wanted to know whether TBC courses had been added; with Gaga, log 12, the second student to bring up TBC unprompted).

## 6. Claims

**Direction (two claims our counts support):** Students come back without being asked: 3 of 5 testers returned on 4 Dec, 11 days after our only message, while the list had not changed. The link travels beyond us: 13 people we never contacted opened it, 5 of them from a link opened inside Facebook, Instagram or Messenger.
**Not yet:** "BeKa spread the link on 4 Dec." The 2 Facebook/Instagram/Messenger visits arrived the same minute he did, but he made no share event that day. Ask BeKa first (section 5).

## 7. What changes

**Comes off the plan, for now:** a hand-sent "new course" reminder as our next test. 3 of 5 testers came back with no reminder. That does not show reminders are unnecessary for everyone (log 10 still says "forgot to check it on time"), so the reminder goes back to the cut list, not out of the product.
**Goes on:** new real courses on the list every week. Nothing has been added since 20 Nov, and 9 of 13 new visitors left without opening a sign-up page.

`Wk8 · Field-week read: predicted 4 sign-up page opens from real people, real 13 (7 people; reconcile 13 = 13); 3 of 5 testers came back on their own on 4 Dec; widest drop between the list and the sign-up page for new visitors (13 to 4), actor: a new visitor arriving through someone else's link to a list unchanged since 20 Nov; hand-sent reminder back on the cut list for now, new real courses every week on (Experiment 1) · evidence: 03-build/analytics/break-readout.md, 03-build/experiments/experiment-1.md · owner: NTS`

## 8. Who is next

**Our field table as a funnel:** asked 5 · link delivered 5 · opened 5 · did the first step (course card) 4 · reached the north star 3

| Next person (code name, role) | Channel, and our evidence for it | Sent by | Sent in the lab? |
|---|---|---|---|
| Gio-2, 2nd-year CS student (log 10) | Direct message. He "forgot to check" a course open 15 to 30 days, which is exactly the case our list is for. | GTS | Sent by GTS, by 4 Dec |
| Niko, introduced by Gio-2 (log 10) | Through Gio-2. A friend passing it on is how 9 of 10 heard about courses. | GTS | Sent by GTS, by 4 Dec |
| Temuri, 2nd-year CS student (log 05) | Instagram message. He missed a TBC course "a year before" (log 05). | NTS | Sent by NTS, Fri 4 Dec |
| Nino-CS, 3rd-year CS student (log 03) | Instagram message. She missed "Do IT" by a day (log 03). Nini came in from Instagram, and 5 new visitors from links opened inside Facebook, Instagram or Messenger. | NTS | Sent by NTS, Fri 4 Dec |
| Giorgi, introduced by Nino-CS (log 03) | Through Nino-CS. Same evidence: friend-to-friend. | NTS, after Nino-CS | NTS asked Nino-CS to forward it, Fri 4 Dec |

**The exact message we sent (NTS to Temuri and Nino-CS on Instagram, Fri 4 Dec):** "გამარჯობა, ჩვენი KIU-ს პროექტისთვის გავაკეთეთ უფასო კურსების სია, რომლებზეც რეგისტრაცია ახლა ღიაა. ამ კვირაში 7-მა ადამიანმა ამ სიიდან რეგისტრაციის გვერდი გახსნა. ხუთშაბათამდე ერთხელ გახსნი და მეტყვი, რა გაკლდა? https://team-repo-whfx.vercel.app" ("Hi, for our KIU project we made a list of free courses with registration open right now. This week 7 people opened a sign-up page from it. Could you open it once before Thursday and tell me what was missing?")

**GTS to Gio-2 (Fri 4 Dec 2026):**

> სალამი, უნივერსიტეტის პროექტისთვის შევქმენით საიტი, სადაც თავმოყრილია უფასო კურსები, რომლებზეც რეგისტრაცია მიმდინარეობს.
>
> გადახედე, როცა დრო გექნება:
> https://team-repo-whfx.vercel.app
>
> ნიკოსაც გაუგზავნე ეს ლინკი, თუ შეგიძლია.

("Hi, for a university project we made a site that gathers free courses with registration open right now. Take a look when you have time: https://team-repo-whfx.vercel.app. Please send this link to Niko too, if you can.")

**Target before Lab 9:** 5 new people with a working link.

