# Positioning

## 1. What we are not

| Refusal | What it costs us | Who asked for it, or where it was cut (log, `DECISIONS.md`, cut list) |
|---|---|---|
| Not a paid-course store | Money from selling courses, and the students who would pay for a course they cannot find free. The C# course one student found "costed money" (log 07), and every course the students took was free (logs 01 to 07) | `03-build/mvp-boundary.md`, cut list: "Paid courses: Never, unless the problem changes" |
| Not every course online | Coverage. We list only courses whose closing date we can stand behind, so a student looking for one skill, like C#, often finds nothing with us (logs 06, 07, 09) | `DECISIONS.md`, Wk9 line: honest closing dates before more courses; `06-strategy/competitive-analysis.md`, lost row 3 |
| Not for working adults | The people most likely to pay. Students gave a date to pay only 0.99 GEL a month (`04-gtm/pricing-test.md`), and one salary needs about 2,866 such customers (`04-gtm/financials/unit-economics.md`, section 7); adults changing careers have budgets | `00-foundation/icp.md`, "What they are NOT" |

"Not a group chat" was cut from this list: GTS would agree in under a second, so it costs us nothing.

## 2. The sentence

> For KIU students who take free outside courses and fear hearing about one a day late, Make Sense? is a list of free courses open for registration right now that shows how many days are left to sign up, quoted from the provider, or says when the provider has published no deadline. Unlike a friend who forwards the link, it is there before registration closes. We are not a paid-course store, a catalogue of every course online, or a tool for working adults.

## 3. Where each part comes from

| Part | The words we used | The file it comes from |
|---|---|---|
| For | KIU students who take free outside courses | `00-foundation/icp.md`; `01-discovery/problem-statement.md`, sentence 1 |
| Who | fear hearing about one a day late | Log 03: "it was a day late so I missed an oportunity"; problem statement, sentence 5 |
| Category | a list of free courses open for registration right now | `03-build/mvp-boundary.md`, journey step 1 |
| That | shows how many days are left to sign up, quoted from the provider, or says when the provider has published no deadline | The "closes in N days" line plus "quoted from [provider]" on cards with a provider date, and "no published deadline" on the rest (`app/app/course-list.tsx`, PR #28, live 29 Dec); `03-build/mvp-boundary.md`, step 2; `DECISIONS.md`, Wk9 line; live at https://team-repo-whfx.vercel.app |
| Unlike | a friend who forwards the link | `06-strategy/competitive-analysis.md`, first column |
| We are not | a paid-course store, a catalogue of every course online, a tool for working adults | section 1 |

## 4. Who agreed

Proposed by NTS on 18 Dec. GTS agreed with the sentence and all three refusals, unchanged (his message to NTS, 29 Dec).

29 Dec, after PR #28 went live: the list now shows a countdown only for dates quoted from the provider, so NTS reworded the "That" part to match (the old words were "shows how many days are left to sign up"). GTS to confirm the new wording.
