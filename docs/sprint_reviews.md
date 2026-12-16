# Sprint Review Records

Owner: Scrum Master
Purpose: record the outcome of each sprint review, the problems found and the
adjustments agreed for the next sprint. These notes feed directly into the
"Feedback" and "Prioritisation" sections of the Agile process report.

---

## Sprint 1 Review — Build & Display

**Demoed:** assembled micro:bit mini-car; LED matrix showing 1, 2 and 3.

**Went well**
- The car chassis was assembled within the first day, leaving enough time for
  the display task.
- Showing numbers on the matrix turned out to be a single `display.show()`
  call, so the task was finished well under its 2 h estimate.

**Problems**
- The first prototype had the motor driver wired to the wrong pins, so the
  wheels spun in opposite directions. Half a day was lost before the wiring
  diagram was re-checked.
- No photos were taken during assembly, which means the build stage has to be
  re-staged later for the report.

**Adjustments for Sprint 2**
- Photograph every stage of the build from now on, not only the finished car.
- Add a short wiring check task to the start of each hardware task.
- Estimate single-call display tasks at 1 h in future sprints; the saving is
  kept as schedule buffer rather than released back into the backlog, so the
  burndown baseline stays comparable across sprints.

**Remaining effort after review:** 31 h (8 h completed).

---

## Sprint 2 Review — Face Recognition

**Demoed:** PC recognises three registered people and sends the matching number
to the board, which lights the corresponding digit.

**Went well**
- Haar cascade detection worked on the first attempt and was fast enough at
  640x480 to keep the preview smooth.
- The mock serial mode allowed the whole pipeline to be developed and
  screenshotted before the micro:bit was connected, which removed the hardware
  dependency from the critical path.

**Problems**
- The recognition accuracy dropped sharply when the room lighting changed.
  The original similarity threshold of 0.60 produced false matches between
  person2 and person3.
- `opencv-contrib-python` was not installed, so the planned LBPH recogniser
  was unavailable and a fallback had to be written mid-sprint.
- Two members pushed to the same branch at the same time, which caused a merge
  conflict in `config.py`.

**Adjustments for Sprint 3**
- Raise the recognition threshold to 0.72 and re-capture the reference faces
  under the same lighting that will be used for the demo.
- Keep the numpy fallback as the default path so the project has no mandatory
  extra dependency.
- One branch per role, one person per branch, as originally planned; the
  conflict was caused by breaking that rule.

**Remaining effort after review:** 15 h (24 h completed).

---

## Sprint 3 Review — Data Protection & Delivery

**Demoed:** SHA-256 hashing of the face embedding, hash record written to disk,
final end-to-end run; report, video and slides submitted.

**Went well**
- Hashing was a small, self-contained change and did not affect the rest of the
  pipeline.
- The 2 h estimate held, confirming that the backlog estimates were realistic
  once the architecture was stable.

**Problems**
- The first cut of the video was 9 minutes long and had to be re-recorded to
  fit the 5 minute limit.
- Some screenshots contained Chinese text in the terminal and IDE, which had to
  be retaken with an English locale.

**Adjustments / lessons**
- Write the demo script before recording, and time each section.
- Set the IDE and terminal to English before starting any work that will be
  screenshotted; retaking screenshots is expensive at the end of a project.

**Remaining effort after review:** 0 h (39 h completed). Project closed.
