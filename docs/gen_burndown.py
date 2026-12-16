"""Generate docs/burndown_chart.xlsx — the Agile burndown chart for Part 1.

Re-run this script to regenerate the chart after editing the task list below
or the actual-remaining hours. Keep the formatting so the chart updates when
you overwrite the "Actual Remaining" column with your real sprint numbers.
"""
import os
from openpyxl import Workbook
from openpyxl.chart import LineChart, Reference
from openpyxl.styles import Font

TOTAL_HOURS = 39
DAYS = 7                    # sprint length in working days
TASKS = [                   # (sprint, id, task, est_hours, role)
    (1, "S1-1", "Set up GitHub repo + 3 branches", 1, "PO"),
    (1, "S1-2", "Assemble the micro:bit mini-car", 3, "Dev"),
    (1, "S1-3", "Write MicroPython to display numbers", 2, "Dev"),
    (1, "S1-4", "Test 1/2/3 on LED matrix, take photos", 1, "SM"),
    (1, "S1-5", "Update Sprint 1 burndown & review", 1, "SM"),
    (2, "S2-1", "Set up PC environment (Python/OpenCV/pyserial)", 2, "Dev"),
    (2, "S2-2", "Implement Haar face detection", 3, "Dev"),
    (2, "S2-3", "Implement face recognition & number map", 4, "Dev"),
    (2, "S2-4", "Implement serial link PC -> micro:bit", 2, "Dev"),
    (2, "S2-5", "Integrate & test end-to-end", 3, "Dev/SM"),
    (2, "S2-6", "Capture reference faces person1/2/3", 1, "PO"),
    (2, "S2-7", "Update Sprint 2 burndown & review", 1, "SM"),
    (3, "S3-1", "Implement SHA-256 hashing of face data", 2, "Dev"),
    (3, "S3-2", "Persist hash records, verify no raw image kept", 1, "Dev"),
    (3, "S3-3", "Merge role branches into main (keep branches)", 1, "PO"),
    (3, "S3-4", "Write Tech Report (incl. Socio-Technical + CDP)", 5, "PO"),
    (3, "S3-5", "Record 5-min video demo, upload to bilibili", 3, "SM"),
    (3, "S3-6", "Build PPT and final no-Chinese cross-check", 2, "All"),
    (3, "S3-7", "Update Sprint 3 burndown & final review", 1, "SM"),
]

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "burndown_chart.xlsx")


def build():
    wb = Workbook()

    # --- Sheet 1: Sprint Backlog ---
    ws = wb.active
    ws.title = "Sprint Backlog"
    headers = ["Sprint", "Task ID", "Task", "Estimate (h)", "Role"]
    ws.append(headers)
    for c in ws[1]:
        c.font = Font(bold=True)
    for row in TASKS:
        ws.append(row)
    total = sum(r[3] for r in TASKS)
    ws.append(["", "", "TOTAL", total, ""])
    for col, width in zip("ABCDE", [8, 10, 52, 14, 10]):
        ws.column_dimensions[col].width = width

    # --- Sheet 2: Burndown + chart ---
    bd = wb.create_sheet("Burndown")
    bd.append(["Day", "Ideal Remaining (h)", "Actual Remaining (h)"])
    for c in bd[1]:
        c.font = Font(bold=True)
    # ideal = straight line from total to 0; actual = placeholder = ideal,
    # overwrite column C with your real numbers at the end of each sprint.
    for d in range(DAYS + 1):
        ideal = round(max(0.0, total - total * d / DAYS), 1)
        bd.append([d, ideal, ideal])   # <-- edit column C with real data
    for col, width in zip("ABC", [8, 22, 24]):
        bd.column_dimensions[col].width = width

    chart = LineChart()
    chart.title = "Project Burndown (Ideal vs Actual)"
    chart.y_axis.title = "Remaining effort (hours)"
    chart.x_axis.title = "Day"
    data = Reference(bd, min_col=2, max_col=3, min_row=1, max_row=DAYS + 1)
    cats = Reference(bd, min_col=1, min_row=2, max_row=DAYS + 1)
    chart.add_data(data, titles_from_data=True)
    chart.set_categories(cats)
    chart.height = 10
    chart.width = 20
    bd.add_chart(chart, "E2")

    wb.save(OUT)
    print("wrote", OUT)


if __name__ == "__main__":
    build()
