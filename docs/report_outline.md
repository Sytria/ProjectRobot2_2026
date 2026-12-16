# Tech Report Outline

Owner: Product Owner
Purpose: structure of the final PDF report. Page budgets are in A4 pages and
are tuned to the limits set by the two templates (Socio-Technical 10-12 pages,
CDP 8-10 pages).

Cover page: the supplied `Tech Report Cover Page` template, filled with name,
NUIST ID, SETU ID, email, GitHub URL and demo video URL. Date: 2026.

Table of Contents follows the cover page and lists every numbered heading.

---

## Part 1 — The Agile Process (approx. 6 pages)

| Section | Content | Source |
|---|---|---|
| 1.1 Project idea | micro:bit robot with PC-based face recognition | assignment brief |
| 1.2 Agile framework | why Scrum; the three roles and the branch mapping | README |
| 1.3 Product backlog | four epics (E1-E4) with priorities | docs/sprint_plan.md |
| 1.4 Sprints | three sprints: goal, user stories, task table, estimate | docs/sprint_plan.md |
| 1.5 Burndown chart | ideal vs actual remaining effort, plus commentary on the deviation | docs/burndown_chart.xlsx |
| 1.6 Sprint reviews | what went well, problems, adjustments carried forward | docs/sprint_reviews.md |
| 1.7 Reflection | how the five concepts (iteration, collaboration, feedback, prioritisation, time-boxing) were applied | written last |

Figures to include: burndown chart screenshot, sprint board screenshot,
GitHub branch list screenshot.

---

## Part 2 — Implementation Report (approx. 10 pages)

| Section | Content |
|---|---|
| 2.1 Introduction | purpose of the artefact, the scenario it addresses, what the demo proves |
| 2.2 System architecture | camera -> PC (detect, recognise, hash) -> serial -> micro:bit LED matrix; one block diagram |
| 2.3 Hardware build | components list, assembly photos, wiring, final car photo |
| 2.4 Software implementation | per module: detector, recogniser, hasher, serial sender, micro:bit firmware; screenshots of each running |
| 2.5 Testing | three registered people plus one unknown; recognition score table; failure cases (low light, glasses, distance) |
| 2.6 Completed source code | full listing of `pc/` and `microbit/`, with file headers |
| 2.7 Git history | `git log --graph --oneline --all` for all three role branches, plus the merge commits |
| 2.8 Video presentation | bilibili URL, what the 5 minute video covers |
| 2.9 Conclusion | what was achieved, limitations (lighting dependence, fixed person set), future work |

Figures to include: block diagram, assembly photos, four screenshots of the
running program (detection, recognition, hash output, serial output), the LED
matrix displaying 1/2/3, Git graph screenshot.

---

## Part 2 Appendix A — Socio-Technical Analysis (10-12 pages)

Follow the supplied template exactly, keeping its numbering:

| Template section | Notes for our project |
|---|---|
| 1. Project Outline and Objectives | face-recognition ID for a small robot; useful for access control and attendance demos |
| 2. Functional Requirements | build, display numbers, recognise faces, protect face data |
| 3. Technologies Used | micro:bit, motor driver, USB camera, Python, OpenCV, pyserial, SHA-256, Git/GitHub |
| 4.1 Privacy Issues | biometric data is special-category; use the ISD privacy framework; consent of the three enrolled people |
| 4.2 Data Protection Issues | GDPR principles: lawfulness, minimisation, storage limitation; we store hashes not images |
| 4.3 Intellectual Property | OpenCV (Apache 2.0), Python (PSF), micro:bit firmware licences; no patented algorithm reused |
| 4.4 Stakeholder and Risk Analysis | enrolled users, bystanders, operator, university; risk table with likelihood/impact/mitigation |
| 5.1 Functional Design and Non-Functional Requirements | use case diagram; accuracy, latency, lighting robustness, security |
| 5.2 Data Requirements and Design | what is captured, embeddings, hash records, retention, no raw image persisted |
| 6. Professional Conduct and Ethics | BCS-style code of conduct; honesty about accuracy limits; no covert capture |

---

## Part 2 Appendix B — Career Development Plan (8-10 pages)

Follow the supplied template exactly, keeping its numbering:

| Template section | Notes |
|---|---|
| 1.1 Personal Audit | skills, strengths, gaps; a simple SWOT of myself |
| 1.2 Goal Setting | SMART goals for 1 year / 3 years / 5 years |
| 1.3 Planning | actions, milestones, resources needed per goal |
| 1.4 Execution | how progress is tracked, review cadence |
| 2. Company Profile | one IoT / computer-vision company relevant to the artefact |
| 2.1 Overview, Values and Culture | mission, stated values, working culture |
| 2.2 Products and Intellectual Property | product lines, patents, trademarks |
| 2.3 Industry Trends and Competitors | edge AI, on-device vision, main competitors |
| 3. Company Suitability | honest fit analysis against section 1 |
| 4. Preliminary Business Plan | product concept, market, staffing, funding, SWOT |
| 5. Online CV and Digital Portfolio | live links plus a short reflection on how they were structured |

---

## Production checklist

- [ ] Cover page fields complete, including both GitHub and video URLs
- [ ] Table of contents generated after the final page numbers are known
- [ ] Both appendices keep the original template headings
- [ ] Every figure has a caption and is referenced in the text
- [ ] **No Chinese anywhere except the school logo on the cover** — check code
      comments, terminal screenshots, IDE menus, Git commit messages
- [ ] Exported to PDF, fonts embedded, page numbers on every page
