-- Run once in the Neon SQL Editor (Neon console > SQL Editor > paste > Run).

create table if not exists courses (
  id              serial primary key,
  title           text        not null,
  provider        text        not null,              -- e.g. TBC, Coursera, RiHEI, EPAM
  hours_total     int,                               -- total hours, as the provider states it
  has_certificate boolean     not null default false,
  opens_at        date        not null,              -- the day registration opened
  closes_at       date        not null,              -- the last day you can still register
  signup_url      text        not null check (signup_url ~ '^https?://'),
  added_at        timestamptz not null default now(), -- when the team added it; drives the "New" label
  closes_at_source text       not null default 'estimate'
                  check (closes_at_source in ('provider', 'estimate')) -- provider: closes_at quoted from the provider's own page or form
);

-- Added on the live database on 11 Dec 2026, for the SLO (03-build/reliability/slo-sheet.md):
-- alter table courses add column closes_at_source text not null default 'estimate' check (closes_at_source in ('provider', 'estimate'));
-- update courses set closes_at_source = 'provider' where id in (5, 6); -- Caritas form: "განცხადების მიღება დასრულდება 2027 წლის 6 იანვარს." (eval case 18)

-- Changed on the live database on 29 Dec 2026: EPAM's page for Modern SAP Development (https://campus.epam.com/en/training/5290,
-- copy of 23 Dec) says "Registration closed", so course 4 no longer shows. Its old closes_at (2027-01-31) was our estimate.
-- update courses set closes_at = date '2026-12-22' where id = 4; -- still 'estimate': we only know it was closed by 23 Dec

create table if not exists signup_clicks (
  id          serial primary key,
  course_id   int         not null references courses(id),
  student_id  text        not null,                  -- anonymous id made up on the student's phone
  clicked_at  timestamptz not null default now()
);

-- Adding a course (one per real course, checked on the provider's own site first).
-- Copy, fill in, run. A course stops showing by itself the day after closes_at.
--
-- insert into courses (title, provider, hours_total, has_certificate, opens_at, closes_at, signup_url)
-- values ('<course title>', '<provider>', <hours>, <true|false>, '<YYYY-MM-DD>', '<YYYY-MM-DD>', '<https://... sign-up page>');

-- Reconcile check (compare with the PostHog count of student_opens_signup_page, same 7 days):
-- select count(*) from signup_clicks where clicked_at > now() - interval '7 days';
