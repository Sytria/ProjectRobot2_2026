# ProjectRobot2_2026 — Face Recognition with a micro:bit Robot

Agile (Scrum) IoT project: a micro:bit mini-car that recognises different
faces with a PC + OpenCV camera and shows a different number on its LED
matrix for each person. Recognised face data is hashed (SHA-256) before
being stored.

```
ProjectRobot2_2026/
├── pc/                 # PC-side Python (camera, face detection/recognition,
│   ├── main.py         #   hashing, serial link to the micro:bit)
│   ├── train.py        #   register a person (vectors only, no images)
│   ├── evaluate.py     #   intra/inter similarity + threshold calibration
│   ├── face_detector.py
│   ├── face_recognizer.py
│   ├── face_hasher.py
│   ├── serial_sender.py
│   ├── config.py
│   ├── README.md       #   module map, data flow, tuning, troubleshooting
│   └── data/           # embedding store (.npz) + hash records (hashes/)
├── microbit/
│   └── main.py         # MicroPython: receive a number, show it on LED matrix
├── docs/
│   ├── sprint_plan.md          # Part 1: Agile / Scrum plan (Epics, User Stories, Tasks)
│   ├── burndown_chart.xlsx     # Part 1: Burndown Chart (Sprint Backlog + chart)
│   ├── gen_burndown.py         # regenerate the Excel above
│   ├── sprint_reviews.md       # Scrum Master: sprint review records
│   └── report_outline.md       # Product Owner: Tech Report structure
├── requirements.txt
└── .gitignore
```

## 1. Setup (PC side)

```powershell
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

## 2. Teach the system the faces (one-time, per person)

```powershell
cd pc
python train.py person1     # stand in front of camera, press S, then Q
python train.py person2
python train.py person3
```

Only numeric feature vectors are saved, to `pc/data/face_embeddings.npz`.
No face image is written to disk at any point - that is the "protect stored
face data" part of the assignment. A SHA-256 digest of each person's samples
is written to `pc/data/hashes/` for integrity checking.

Edit `PERSON_TO_NUMBER` in `pc/config.py` to change which number each person
maps to (default: 1/2/3).

## 3. Run the demo

```powershell
cd pc
python main.py
```

A window opens showing the camera feed with: the detected face box, the
recognised person + similarity score, the number sent to the robot, the
SHA-256 hash of the face, and whether the serial link is LIVE or MOCK.
Press **Q** to quit.

> If no micro:bit is connected, `serial_sender` falls back to **mock mode**
> and prints the number instead — the on-screen demo still works, which is
> perfect for report screenshots before the hardware is ready.

## 4. micro:bit side

Flash `microbit/main.py` onto the board using the
[micro:bit Python Editor](https://python.microbit.org/). It listens on the
USB serial port (115200 baud) and shows whatever number the PC sends.

---

## 5. GitHub — repository & branch strategy

The assignment requires a remote repository named **`ProjectRobot2_2026`**
and a **separate branch for each role** (do **not** delete them after
merging).

| Branch        | Role           | Typical contents                                            |
|---------------|----------------|-------------------------------------------------------------|
| `main`        | —              | final, merged, deliverable version                          |
| `product-owner`  | Product Owner | docs/, Tech Report, Socio-Technical report, CDP, backlog   |
| `scrum-master`   | Scrum Master  | burndown_chart.xlsx, sprint reviews, video demo, PPT       |
| `developer`      | Developer     | pc/ + microbit/ source code, integration fixes             |

In a group, each member owns one role-branch. If you work solo you act as
all three roles and still commit on each branch so the Git history shows
all three perspectives (the assignment asks for the command history of all
team members / roles).

### Initialise (PowerShell, one command per line)

After creating an **empty** `ProjectRobot2_2026` repo on GitHub:

```powershell
git init
git add .
git commit -m "Initial project scaffold"
git branch -M main
git remote add origin https://github.com/Sytria/ProjectRobot2_2026.git
git push -u origin main

git checkout -b product-owner
git push -u origin product-owner
git checkout -b scrum-master
git push -u origin scrum-master
git checkout -b developer
git push -u origin developer
git checkout main
```

### Daily workflow

```powershell
git checkout developer          # switch to your role branch
# ... edit, test ...
git add .
git commit -m "S2-3 implement face recognition number map"
git push
```

### Final merge (keep the branches!)

```powershell
git checkout main
git merge product-owner
git merge scrum-master
git merge developer
git push origin main
git push origin --all            # make sure every branch exists remotely
```

> Commit messages, branch names and file names must all be in **English**
> (the report forbids any Chinese except the cover-page school logo).
