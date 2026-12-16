# Part 1 — The Agile Process (Sprint Plan)

> Project: RobotProject2 — Face Recognition with a micro:bit robot
> Framework: Scrum (3 sprints). The student acts as Product Owner, Scrum
> Master and Developer, each role using its own Git branch (see README).

## Key Agile Concepts Applied

- **Iterative & Incremental Development** — the robot is delivered in small
  working increments: build + LED display, then face recognition, then data
  protection.
- **Collaboration** — three roles (PO / SM / Dev) split across branches and
  merged back into `main`.
- **Feedback** — each sprint ends with a short review of the working
  increment and an update to the Burndown Chart.
- **Prioritisation** — tasks are ordered by value: core movement & display
  first, then the differentiating feature (face recognition), then security.
- **Time-boxing** — every sprint is a fixed 2–3 day window.

---

## Product Backlog (Epics)

| Epic | Description | Value |
|------|-------------|-------|
| E1 | Build the micro:bit robot & show numbers on the LED matrix | Core / Must |
| E2 | Recognise different faces and bind each to a number image | Core / Must |
| E3 | Protect stored face data (hashing) | Security / Should |
| E4 | Documentation, video demo & final integration | Delivery / Must |

---

## Sprint 1 — Build & Display (2 days)

**Goal:** A working robot car whose LED matrix can show user-defined numbers.

### User Stories
- As a developer, I want to build a micro:bit robot car so that I have a
  physical platform for the project.
- As a developer, I want to show numbers (1, 2, 3) on the micro:bit LED
  matrix so that the robot has a visible output channel.

### Tasks (estimate in hours)
| ID  | Task                                              | Est (h) | Role    |
|-----|---------------------------------------------------|---------|---------|
| S1-1| Set up GitHub repo `ProjectRobot2_2026` + 3 branches | 1     | PO      |
| S1-2| Assemble the micro:bit intelligent mini-car       | 3       | Dev     |
| S1-3| Write micro:bit MicroPython to display numbers    | 2       | Dev     |
| S1-4| Test numbers 1/2/3 on the LED matrix, take photos | 1       | SM      |
| S1-5| Update Sprint 1 Burndown & review notes           | 1       | SM      |
| **Total** |                                               | **8**   |         |

---

## Sprint 2 — Face Recognition (3 days)

**Goal:** The PC recognises different faces and sends the matching number to
the robot, which displays it on the LED matrix.

### User Stories
- As a developer, I want to recognise different faces using the robot's
  camera so that the system can tell people apart.
- As a developer, I want to link a different face with a different number
  image on the LED matrix so that each person gets a unique visible ID.

### Tasks (estimate in hours)
| ID  | Task                                              | Est (h) | Role    |
|-----|---------------------------------------------------|---------|---------|
| S2-1| Set up PC environment (Python, OpenCV, pyserial)  | 2       | Dev     |
| S2-2| Implement Haar face detection on the PC           | 3       | Dev     |
| S2-3| Implement face recognition & person→number map    | 4       | Dev     |
| S2-4| Implement serial link PC → micro:bit              | 2       | Dev     |
| S2-5| Integrate & test end-to-end (face → number → LED) | 3       | Dev/SM  |
| S2-6| Capture reference faces (person1/2/3)             | 1       | PO      |
| S2-7| Update Sprint 2 Burndown & review notes           | 1       | SM      |
| **Total** |                                               | **16**  |         |

---

## Sprint 3 — Protect Face Data & Deliver (2 days)

**Goal:** Recognised faces are hashed before storage; final report, video and
presentation are produced.

### User Stories
- As a developer, I want to protect stored face images so that biometric
  data cannot be recovered from disk.

### Tasks (estimate in hours)
| ID  | Task                                              | Est (h) | Role    |
|-----|---------------------------------------------------|---------|---------|
| S3-1| Implement SHA-256 hashing of face embeddings      | 2       | Dev     |
| S3-2| Persist hash records, verify no raw image is kept | 1       | Dev     |
| S3-3| Merge role branches into `main` (keep branches)   | 1       | PO      |
| S3-4| Write Tech Report (incl. Socio-Technical + CDP)   | 5       | PO      |
| S3-5| Record 5-min video demo, upload to bilibili       | 3       | SM      |
| S3-6| Build PPT and final cross-check (no Chinese)      | 2       | All     |
| S3-7| Update Sprint 3 Burndown & final review notes     | 1       | SM      |
| **Total** |                                               | **15**  |         |

---

## Total Effort
- Sprint 1: 8 h  ·  Sprint 2: 16 h  ·  Sprint 3: 15 h  =  **39 h**
- Projected days: 2 + 3 + 2 = **7 working days**

The Burndown Chart in `docs/burndown_chart.xlsx` tracks the **ideal vs.
actual remaining hours** across these 7 days and is updated at the end of
each sprint with the real numbers.
