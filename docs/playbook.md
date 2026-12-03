# DevLeague Course Playbook: Every Step, Start to Finish

*Version 3.3, December 3, 2026 (3.3: per-cohort theme-style step and script revision after the first live cohort; 3.2: slides are for presenting only and never go to students; 3.1 adds the rest of the Security+ course-level set to Phase 5b: Trap Atlas, Domain Cheat Sheets, After the Exam, Instructor and TA Guide, Coverage Matrix, with a completeness check in the extras build; v3 added the course-level extras phase, the Moodle tools and settings file, the access and approvals list, the per-cohort runbook, the handout style setting and the PDF check; v2 added the shared kit, automatic checks, saved build settings and the short handoff). Written from what Security+ (Moodle course 43) and Network+ (N10-009) actually went through. Use it for every new course. Session-level build rules (script, deck, quiz, lab, QA) are in the build standard, `devleague-course-kit/skill/SKILL.md` (saved as the devleague-course-builder skill); this playbook covers the whole course around them.*

## How the work is run

- **Three files per course:**
  - `claude/<course>_handoff.md`: current status only, kept under about 6 KB: state, the status table (one row per session or phase), what's next, the next chat's prompt. Every chat starts with "Read claude/<course>_handoff.md in the test prep project and pick up from there," and ends by updating it.
  - `docs/<course>_history.md` (repo only, to keep project reads small): what happened and why, newest first. Only read when an old detail is needed. When the handoff grows past about 6 KB, move finished sections here.
  - `docs/<course>_packages.md` (repo): one row per session with the zip Josh holds and what it replaced.
- **One shared kit, one repo per course.** The kit (tools, build standard, this playbook, templates) is shared by every course, so a fix is made once. A course repo (for example `death2norm/devleague-netplus`) holds only `src/`, its own `tools/` (slide generators, run-sheet overrides), `pkt/`, `bank/`, `docs/` and three settings files: `course.env`, `sessions.tsv`, `course_lint.tsv`. Brand assets come from the kit (a course can override one in its own `assets/`). In every chat, attach and clone the kit and the course repo side by side in /home/claude; the course's `./setup.sh` builds the workspace. The repos are the source of truth; project copies are backups. A new course starts with `devleague-course-kit/new_course.sh`.
- **Checks that need a person never block a build.** Anything that needs Josh, a TA or the admin (Packet Tracer features, TryHackMe rooms, logo, Moodle version) goes into `docs/<course>_final_checks.md` with exact steps, and the build uses a printed fallback in the meantime.
- **Independent review at every gate.** Each week's plan is reviewed by a fresh agent before Josh sees it, each built week gets a fact-check and coverage check, and the practice bank gets its own review. The reviewer never sees the build chat.
- **Ask once, at the start of each phase.** Each phase below starts with its access and approvals list. Collect every answer in one message (AskUserQuestion, up to four questions) before starting, so the build never stops halfway for a sign-in or a yes.
- **Ask Josh first** before anything that emails people or changes Moodle site settings. Josh uploads to Drive himself when the course is done; nothing goes to Drive piecemeal.
- **Weekly release** (Josh, December 3, 2026). Each week's three session sections open the Sunday before that week at 6:00 PM Eastern (Moodle "Restrict access: from date" on the section); Start Here is open from Week 0; the Domain Cheat Sheets and Trap Atlas open with Week 2. The refund policy's first week ends Saturday night of Week 1, so nobody past the 75% window has seen more than Week 1. Each master's start date is a sample Week 1 Monday (January 11, 2027) and the dates are set against it; a cohort copy with its own Week 1 Monday as the start date shifts every opening automatically.
- **No slides for students** (Josh, December 3, 2026). The deck is built for presenting: short cue phrases, and practice slides that show only the answer. Students get each session's handout and the recording, never the deck or a PDF of it. Moodle gets no slides file.
- **Documents for others** (Robert, Peter, admins) use plain language, assign work to Josh, and are PDFs, not Claude docs.

## Access and approvals (ask once, at the start of each phase)

| Phase | Ask Josh for, in one go |
|---|---|
| 1 Plan | Approval of each week's specs (after the independent review); the empty GitHub repo |
| 2–4 Build and reviews | Nothing routine. Only facts the course map doesn't settle |
| 5 Bank | Nothing routine |
| 5b Extras | Chrome with the Claude extension, signed in to Moodle (admin), TryHackMe and any lab site; computer use on his computer for desktop lab tools (Packet Tracer) and the folder to save into (for the Week 0 test file); the contact email and website for the handbook if they differ from support@devleague.com and devleague.com |
| 6 Hands-on checks | Computer use and the lab tool open; Chrome signed in to TryHackMe; which folder to save .pkt files in |
| 7 Moodle | Chrome signed in as site admin; approval, given up front, for the test-student pass (course visible about 15 minutes, welcome message off for the test enrolment, "Log in as" signs him out); anything that would email people or change site settings stays a separate question |
| 8 Hand-over | Nothing; Josh uploads to Drive |

A decision that can't be undone (deleting, emailing students, making a course visible to real students) is always its own question, even if the phase list covered it in general.

## Phase 1: Course plan (one chat, plus approvals)

0. Make the repo skeleton: `devleague-course-kit/new_course.sh <key> <PREFIX> "<Course>" "<DECK LABEL>" "<Exam>"`; Josh creates the empty private GitHub repo and the skeleton is pushed to it.
1. Pull the official exam objectives into `docs/objectives_<exam>.md`; add the sub-bullets (`docs/objectives_<exam>_detail.md`) week by week before each review.
2. Write the course map (`docs/<course>_course_map_v1.md`): constants table (exam facts, prefix, voucher rule, LMS, labs), domain weights, the 18-session map with objectives, lab size (S/M/L) and lab source, practice-bank split per session (25 each, about 425), PBQ types for Session 17, Week 0 additions.
3. Check every lab source: TryHackMe room slugs and free vs. Premium (room database, then the live site in Josh's Chrome); Packet Tracer only where it can actually show the skill.
4. Write the specs one course week (3 sessions) at a time: blocks, Break 1 position, lab artifact, check-first ticket, exam terms, bank split. Independent agent reviews the week's specs; apply fixes; Josh approves.
5. **Lab check before scripts:** as soon as a week's specs are approved, open each assigned TryHackMe task in Josh's Chrome and test each Packet Tracer feature the labs rely on (computer use on Josh's computer). On Network+, these checks came after all 18 sessions and forced rebuilds of eight of them.
6. Put the course's settled facts (pass mark wording, voucher rule, exam facts with the date they were checked) in the course map, and any wording that must never appear in `course_lint.tsv`.

## Phase 2: Build, one session per chat

1. Prompt pattern (keep in the handoff): attach and clone `death2norm/devleague-course-kit` and the course repo side by side in /home/claude, run the course's setup.sh, build Session N with the build standard, copy sources back, commit and push, send the package, update the handoff. Packet Tracer sessions add: write `src/ptbuild_SNN.md`, build the build-sheet docx, mark every [VERSION CHECK] step with a fallback, add new checks to the final checks file.
2. Script timed at 130 words a minute plus 1 minute per practice question; run sheet ends 2:53–2:58; handout 2 pages; deck renders checked.
3. Quiz 10 questions (12 if coverage needs it); from Session 4 on, Moodle adds 2 random questions from the Session 3 category (subnetting/crypto core).
4. Questions: spread practice-question answers across A–D; keep keys from being the longest choice; write the nightly quiz after the script with new scenarios, numbers and choices; then have an agent that hasn't seen the key answer every new item (any disagreement means a rewrite).
5. `python3 tools/checks.py NN` must show 0 FAIL; look at every WARN. The handout is built in the course's style (`HANDOUT_STYLE` in `course.env`: A polished, B cheat sheet, C study guide, or plain; Network+ uses B, with the check-yourself line in the homework bar) by `tools/build_handout.py`. Every deck goes through `tools/deck_wrap_check.py` (renders it and fails on a word split across two lines; `build_pptx.py` shrinks long words to fit their box, and breaks identifiers that still can't fit at a camelCase or _ join). Every student PDF then goes through `tools/pdf_check.py`, which fails on markdown leftovers (backticks, `**`, `#` headings, link syntax, table pipes, HTML comments, missing screenshots) and on a handout over 2 pages. `tools/rebuild.sh NN` runs the checks itself, works out the script's meta line, adds the Packet Tracer build sheet and .pkt files, and builds the package. The first build of a session sets its minutes: `tools/rebuild.sh NN 40 20` (saved in `sessions.tsv`).
6. Package name `<Prefix>_SNN_Package_<date>.zip`; a rebuild on the same day becomes `..._<date>b`, then `c`. Update `docs/<course>_packages.md`.
7. **Speed:** once a week's specs are approved, its three session chats can run at the same time. Each touches only its own session's files and updates only its own row in the handoff's status table.

## Phase 3: Weekly review (one chat per course week)

1. Add the week's objective sub-bullets to the detail file.
2. One independent agent fact-checks and coverage-checks scripts, quizzes and keys against those objectives (model: the previous week's `docs/review_weekN.md`). Report sections: MUST FIX, SHOULD FIX, NOTE, coverage gaps.
3. The reviewer also does a "could this story really happen" pass: each story's mechanism traced step by step.
4. Once a week, a second model from another vendor (Grok did this for Network+) audits the same files. On Network+ one end-of-course audit found 76 issues after six weekly reviews; weekly is cheaper than rebuilding all 18 sessions.
5. Apply fixes, rebuild the affected packages, commit, send, update the handoff. Add each mistake the reviewers caught to `docs/pitfalls.md`, and any wording to ban to `course_lint.tsv`. Coverage items that are only taught as traps go to the bank list.

## Phase 4: Session 17 and 18 (course-level sessions)

- Session 17: domain review by weight plus one PBQ simulation per type, groups rotating; PBQs also built as Moodle drag-and-drop items for an optional workshop quiz.
- Session 18: special timing (briefing 15, Practice Exam B 90, break 10, review 45, close 20). The review uses trap clinics mapped to the most-missed questions, never shows Exam B questions. Voucher and policy lines come from `claude/secplus_program_decisions.md` (same rules for every course): pass mark written as marks out of 90 (77 of 90), voucher code by email within 3 business days, camera-failure and lost-time rules.
- Build with `tools/rebuild.sh 18` (the kit's `build_s18.sh`; the course supplies `tools/slides_s18_gen.py`); proctoring checklist for the TA; Moodle checklist with Practice Exam B settings.
- **Week 0:** `tools/build_week0.sh` builds the orientation package (script, slides, warm-up quiz, run sheet, handout, Moodle checklist; the course supplies `tools/slides_s00_gen.py`).
- **Review sessions with timed workshop rounds** (AWS Developer S11): put `src/rounds_SNN.gift.txt` and `src/roundskey_SNN.md` in place and `rebuild.sh` adds the rounds GIFT to Moodle/ and the key to Instructor/.
- **Code or CLI labs:** starter files go in `src/lab_SNN/`; `rebuild.sh` zips them as `<Prefix>_SNN_LabFiles.zip` in Student/ (without node_modules) and keeps a copy in _build.

## Phase 5: Practice bank and Practice Exams A–D

1. About 425 multiple-choice items (25 per session for Sessions 1–17) plus drag-and-drop, each tagged domain, objective, and (for Pool B) the Session 18 clinic number. Sources in `bank/src/`; build with `bank/tools/build_bank.py`.
   **New courses (from AWS Developer, Dec 2026):** write one `bank/bank_sNN.py` per session with the kit's `tools/bankgen.py` (`b.q(...)` single answer, `b.m(...)` multiple response; the first wrong choice is the trap), run each from the course repo with `PYTHONPATH=tools python3 bank/bank_sNN.py` (writes `src/bank_SNN.json`), then in the workspace `tools/build_pools.py` deals sealed Pools A–D to `POOL_SHAPE` in `course.env` (for example `POOL_SHAPE="D1:20,D2:17,D3:14,D4:14"`). It writes Moodle XML (import these: multiple-response items use the All-or-Nothing Multiple Choice plugin, qtype_multichoiceset, so a partly right answer scores 0 like the real exam), GIFT fallbacks, a Spares file, the key and a coverage report.
2. Four sealed pools, one per exam (A diagnostic before Week 6, B live in Session 18, C and D at home after a study plan). Every pool meets the draw per domain; Pool B items carry the clinic number in the name ("B-D5-014 C15"); no Session 18 clinic practice question, nightly quiz practice question or close copy goes into B, C or D. Items that are only safe in Pool A carry "(A only)".
3. Even out answer lengths (the key is the longest choice in no more than about a third of items, never twice the longest distractor); run the similarity check against every quiz and script question.
4. Independent review of the bank; apply; export Moodle XML and GIFT; zip as `<Prefix>_PracticeBank_<date>.zip`. Any later change re-deals the pools, so only the newest zip is ever imported.

## Phase 5b: Course-level extras (every course gets them)

Security+ had these from the start; Network+ got most of them on Nov 12 and missed four (the Instructor and TA Guide, the Domain Cheat Sheets and Trap Atlas, the After the Exam guide and the Coverage Matrix) until Nov 13. Start from the templates, so a new course gets all of them by default, and don't call a course complete until `build_extras.sh` prints "Extras complete" with no warnings.

1. `devleague-course-kit/tools/new_extras.sh <course repo>` makes `extras/` from `templates/extras/` (and `moodle.json` from its template). `templates/extras/README.md` lists what to rewrite per course.
2. Write the course's versions:
   - **Start Here:** Student Handbook (policies from `claude/secplus_program_decisions.md`, contacts support@devleague.com), Week 0 Checklist, welcome page (cohort details left as placeholders for the runbook).
   - **Week 0 orientation (1 hour):** script and slides (how the course runs, the voucher, the tools, live lab-tool checks, a warm-up), a 10-question warm-up quiz, and a lab-tool test file if the course uses a desktop tool.
   - **Quick Starts** for each lab platform, with screenshots taken in Josh's Chrome and, for desktop tools, on his computer (`extras/shots/`). Check the vendor's current download page, sign-in and system requirements on the day.
   - **Acronym set:** `acronyms.tsv` (meanings and notes in our own words), printable glossary with the interest-list back page, matching drills, flashcards CSV, Moodle glossary.
   - **Mixed Reviews 1–5 and the Week 3 Checkpoint:** `mixed_reviews.tsv`; the build fails if a draw is bigger than a session's quiz.
   - **PBQ Practice Pack:** about 10 drag-and-drop PBQs (`pbq_pack.py`), Moodle XML, printable PDF and key; never a copy of a workshop or bank item.
   - **Study aids:** `domains.tsv`; the **Trap Atlas** from `traps.tsv` (start with `tools/trap_extract.py src`, then condense every trap in our own words); **Domain Cheat Sheets** (`cheat_sheets.md`, one page per domain, from the handouts); the **After the Exam** guide (CompTIA facts checked on the day).
   - **Staff:** the **Instructor and TA Guide** (`instructor_guide.md`: policies from the handbook, Session 18 roles from the Proctoring Checklist, email templates and the study plan template) and the **Objective Coverage Matrix** (generated from `objectives.md`, slide tags, quizzes and the bank pools; fix every Gap before launch).
3. `tools/build_extras.sh` checks that every item is present and free of `{{ }}` placeholders, builds everything into `out/Course/` and `<Prefix>_CourseExtras_<date>.zip`, and runs the PDF check. It warns if the cheat sheets run past one page per domain or the scripts have trap paragraphs the atlas lacks.
4. Independent review of the extras (facts, every PBQ answer traced, a sample of Trap Atlas rows against the scripts, cheat-sheet facts, the instructor guide's policies against the handbook and Session 18 docs), then fixes.
5. Moodle (Phase 7, extras steps) and the test-student pass.

## Phase 6: Hands-on checks (Josh's computer and Chrome)

- **Packet Tracer:** build every starter and finished .pkt from the build sheets with computer use on Josh's computer (Packet Tracer installed and signed in; ask which folder first). Save after each lab, paste configs through the clipboard, record every [VERSION CHECK] Yes/No in the final checks file, apply fallbacks, copy the .pkt files into `pkt/Student` and `pkt/Instructor`, and rebuild those sessions so the .pkt files are inside their packages.
- **TryHackMe:** in Josh's Chrome (he's signed in), open every assigned room, confirm task numbers and titles, confirm free vs. Premium, and start any instructor-demo machine once (then terminate it). Fix lab guides that changed and rebuild those packages.
- **Logo and any other person checks** stay in the final checks file until Josh closes them.

## Phase 7: Moodle import (Josh's Chrome, site admin)

The site is learn.devleague.com (Moodle 4.5, Moove theme). There is no server access, so everything is done through the web interface in Josh's Chrome, signed in as site admin. Security+ is the model: course 43, recorded step by step in `claude/moodle_import_checklist.md`. Start a running checklist for the new course the same way (`claude/<course>_moodle_checklist.md`) and tick items off as they're done.

1. **Site readiness (once per course, read only):** Moodle version (4.3+ needed for per-domain grade items), question types enabled (drag and drop into text, onto image, select missing words, matching, essay, description), upload limit, completion tracking. Don't change site settings without asking Josh.
2. **Master course:** create it hidden, in the DevLeague category, Custom sections, 20 sections (Start Here, Session 01–18 with titles, Practice Exams, Course Resources), completion on. Short name `<COURSE>-MASTER`.
3. **Gradebook:** Lab Completion scale (Incomplete, Complete); categories Labs, Session Quizzes, Reflections, Practice Exams, and Practice (not counted) at weight 0; course and category totals hidden from students; "Calculated weight" and "Contribution to course total" columns hidden.
4. **Question banks:** import every session quiz (GIFT) into its Session category; the four pool XML files into Practice Bank / D1–D5 / Pool A–D; the Session 17 PBQ Workshop XML; reflection essays (3 per session, 5 marks each, TA rubric in grader info); the honor statement as a Description item. Never import per-session bank files, so Pool B stays sealed.
5. **Sections 1–16:** Student Handout (no slides: they stay with the instructor), Lab assignment (Lab Guide pasted as the description, worksheet attached, .pkt starter attached for Packet Tracer labs, submissions limited per the checklist, Lab Completion scale, Labs category, no dates), Reflection (3 essays, 15 marks, 1 attempt), Exam-Style Quiz (unlimited attempts, shuffle, deferred feedback; plus 2 random from the Session 3 category from Session 4 on).
6. **Sessions 17 and 18, and Practice Exams:** Session 17 adds the PBQ Workshop quiz (optional, ungraded). Practice Exams A–D: 90 minutes, auto-submit, 1 attempt, one per page, free navigation, shuffle, review shows Marks only (plus overall feedback), 90 random slots from the exam's own pool in domain order, maximum grade 90, grade to pass 77.00, overall feedback boundary entered as the mark 77, per-domain grade items on the quiz Grades page. B goes in Session 18 (password set the day before, instructor only); A and D in Practice Exams; C and D hidden, restricted to their candidate groups, honor statement first.
7. **Weekly release:** each session section gets Restrict access, Date, from the Sunday before its week at 6:00 PM Eastern, shown greyed out (Sessions 1–3 Week 1, 4–6 Week 2, and so on); the Domain Cheat Sheets and Trap Atlas from Week 2; set the master's start date to the sample Week 1 Monday first.
8. **Completion and enrolment:** view for files, submit for labs, an attempt for reflections and PBQ quizzes, a grade for exam-style quizzes, none on practice items. Manual enrolment on; self-enrolment and guest access off; no content change notifications.
9. **Test-student pass:** enrol the test account as Student, use "Log in as," make the course visible only for the test, then check: session materials show, hidden items stay hidden, one quiz attempt scores and shows feedback, a drag-and-drop PBQ saves, a random-draw quiz starts, Practice Exam A shows 90 minutes and 1 attempt, a lab shows "Add submission," the grades page shows no totals. Hide the course again.
10. **Per cohort:** follow the per-cohort runbook below.
11. **Extras (Phase 5b):** import the warm-up, acronym drills and PBQ Practice Pack questions; add Start Here files, the welcome page and the Week 0 Warm-Up; Mixed Reviews 1–5 at the end of Sessions 3, 6, 9, 12 and 15 and the Week 3 Checkpoint in Session 9; the PBQ Practice Pack quiz and printable in Session 17; After the Exam in Session 18; the glossary, printable glossary, drills, flashcards, Domain Cheat Sheets and Trap Atlas in Course Resources. The Instructor and TA Guide and the Coverage Matrix are staff files: they go to the instructor, TA and program team, not into Moodle. Practice items: Practice (not counted), unlimited attempts, no completion.

**Moodle tools (kit `tools/moodle/`), driven by the course's `moodle.json`:**
- `moodle.json` (course repo): course id, model course, question root, context id, section numbers, the first session-quiz category id, practice-exam draws, and the extras list (each item's section, type, file and the Security+ activity to copy settings from).
- `moodle_plan.py`: prints the steps in order from `moodle.json` and checks every file exists (`--js` adds the helper calls).
- `moodle_helper.js`: load into Josh's Chrome on any Moodle page (quickest: add a file input with the JavaScript tool, put the helper in it with the file-upload tool from the workspace, then `(0,eval)(await input.files[0].text())`; pasting the 15 KB also works); it drives Moodle's own forms with his session: question imports, new activities with files, copy settings from a model activity, random slots, slot listing, glossary import. Files go in through a hidden file input filled by the browser's file upload tool. It never changes site settings.
- `moodle_reflections.py`: the reflection essays and the honor statement, from the session Moodle checklists.
- `lab_html.py`: the lab guides as clean HTML for the lab descriptions (pasting raw markdown flattens the lists).

**What made the Network+ import fast (Nov 12, about 2 hours):** combine every session GIFT file into one import (the `$CATEGORY` lines keep them apart); import each pool XML separately; make the reflections and honor statement with the course repo's `tools/moodle_reflections.py`; copy each new activity's settings from the matching Security+ activity (course 43) and change only what differs; check the random slots' domain order and the domain grade items after each exam. In Exams C and D, put the honor statement alone in an unshuffled first quiz section, so section shuffle can't move it. Before enrolling the test account, switch off the course's manual-enrolment welcome message and switch it back on afterwards, so no email goes out. "Log in as" ends Josh's admin session: he signs back in before the course is hidden again.

## Per-cohort runbook (every cohort, every course)

**Before a cohort launches (at least 2 weeks ahead):**
- [ ] Cohort dates set; Week 0 date and time; class days and times confirmed (handbook says "to be confirmed" until then).
- [ ] Contacts in every student document point to support@devleague.com and the website is right (Security+'s handbook still has [email] placeholders: fix before its first cohort).
- [ ] Links checked: the welcome page, every Quick Start (vendor download pages and sign-in steps change), every TryHackMe room in the lab guides, the website link on the printable glossary.
- [ ] Vendor versions checked: the lab tool's current version still opens the course files (Network+ files are Packet Tracer 9.0.1).
- [ ] TryHackMe Premium seats bought and invites ready (Ubol); Zoom meeting and breakout groups set; Slack channel made; TA hired and given a Moodle account.
- [ ] Vouchers in hand or ordered for the cohort size (Josh).
- [ ] Enrollment agreement signed by each student (refund terms match the handbook).
- [ ] Staff have the Instructor and TA Guide (latest version) and know their Section 14 duties; the program team has its email templates and study plan template (Appendices A and B).
- [ ] `build_extras.sh` still prints "Extras complete" with no warnings, and the Coverage Matrix shows no Gaps.

**Moodle course copy:**
- [ ] Copy the master without user data (Copy course, or Backup and Restore). Name `<Course> Cohort N`, **start date = the Monday of Week 1** (so the weekly openings land on the right Sundays), end date set, still hidden. Check one section's "Available from" date after the copy. In daylight saving time (March–November) the openings show as 7:00 PM Eastern instead of 6:00; move them only if it matters.
- [ ] Theme styles: add the copy's course id to the `$tp-courses` line (week headings and session cards) and its four practice exams' ids (cmids) to the `$tp-exams` list (exam-style screen) in Site administration > Appearance > Moove > Advanced > Raw SCSS (Josh's OK, site setting). Sources: `claude/moodle_restyle/`.
- [ ] Welcome page: Week 0 date, session days and times, Zoom link, calendar link.
- [ ] Manual enrolment: decide on the welcome email (it goes "from the course contact"); enrol students and the TA (non-editing teacher), instructor as teacher.
- [ ] Groups: breakout groups of 4–5; Exam C and Exam D candidates stay empty.
- [ ] Optional open dates for the Mixed Reviews and Checkpoint.
- [ ] Practice Exam A open at least 48 hours before Session 17, closes before Session 18. Exam B: open and close times for Session 18; password set the day before, given only to the instructor. Exams C and D: opened per student.
- [ ] Accommodations: user overrides for CompTIA-approved extra time.
- [ ] Make the course visible on the Week 0 date (Josh says yes).

**During the cohort:**
- [ ] Week 0 recording into Start Here; each session's recording URL after class.
- [ ] TA: reflections and labs graded; make-up checks after 7 days.
- [ ] After Exam B: study plans within two business days; add students to the Exam C group; voucher codes within 3 business days of a qualifying score.
- [ ] Course survey link in Session 18.

**After the cohort:** export grades; note every problem in the course's history file and fix the master, then the kit if it applies to every course.
- [ ] **After the course's first live cohort only:** revise each instructor script from that session's recording transcript and the instructor's feedback (what ran long or short, questions students asked, stories that didn't land, slides that needed more or less); update the key-point outline box at the top of each block to match; rebuild the packages; note the changes in the course's history file.

## Phase 8: Hand-over

- Final bundle: every session package (newest letter of each), the practice-bank zip, the course extras zip, the final checks file with every item closed or assigned. Josh uploads to Drive.
- The handoff ends with what's left for people (admin, TA, Josh) and nothing left for a build chat.

## Course types (to add as each is needed)

The phases above are written for 18-session certification prep. Other course types reuse the same kit, tools and review steps, with their own time model, assessments and Moodle setup:
- **CPE webinar (NASBA, group internet based):** learning objectives, program level (basic, intermediate, advanced, update or overview), prerequisites, field of study and credits (50 minutes = 1 credit); at least 3 content-related polling questions per credit, with participants told beforehand how many there are and how many they must answer; each participant's response to each poll kept as the attendance record; the evaluation form; certificates with the required fields (templates in `claude/cpe_certificate_templates.md`). A tax subject needs a reviewer who is a CPA, an EA or a tax attorney. To be written up as its own phase list before the first CPE course is built.
- **Short course or workshop:** to be defined.
