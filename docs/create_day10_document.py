from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Inches, Pt


OUT = Path(__file__).with_name("Day10_Backend_API_Engineering_Document.docx")

doc = Document()
section = doc.sections[0]
section.top_margin = Inches(0.7)
section.bottom_margin = Inches(0.7)
section.left_margin = Inches(0.75)
section.right_margin = Inches(0.75)

title = doc.add_heading("Day 10 - Backend API Engineering & Data Persistence", level=1)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

subtitle = doc.add_paragraph("Full Stack Track | FastAPI + SQLAlchemy + SQLite + Alembic")
subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER

meta = doc.add_table(rows=4, cols=2)
meta.style = "Table Grid"
meta_data = [
    ("Learner Name", "bhagi"),
    ("Email", "nbhagi@gmail.com"),
    ("Project", "D:\\Day10-FS01"),
    ("API Title", "Day 10 Ticket API"),
]
for row, values in zip(meta.rows, meta_data):
    row.cells[0].text = values[0]
    row.cells[1].text = values[1]

doc.add_heading("1. Day 10 Objective", level=2)
doc.add_paragraph(
    "ఈ labలో FastAPI ద్వారా persistent Ticket API build చేయాలి. "
    "Endpoints validatedగా work అవ్వాలి, SQLite databaseలో data save/modify/delete అవ్వాలి, "
    "Alembic migration apply అవ్వాలి, and integration tests pass అవ్వాలి."
)

doc.add_heading("2. Tools Required", level=2)
for item in [
    "Python 3.12",
    "VS Code",
    "FastAPI + Uvicorn",
    "SQLAlchemy",
    "Alembic",
    "SQLite",
    "pytest",
    "Swagger UI (/docs)",
]:
    doc.add_paragraph(item, style="List Bullet")

doc.add_heading("3. Project Setup - Step by Step", level=2)
steps = [
    ("Open terminal in D:\\Day10-FS01", "Project root open చేసి terminal start చేయండి."),
    (
        "Activate virtual environment",
        r".\venv\Scripts\Activate.ps1",
    ),
    (
        "Install dependencies",
        r".\venv\Scripts\python.exe -m pip install fastapi uvicorn sqlalchemy alembic pytest httpx",
    ),
    (
        "Initialize migrations",
        r".\venv\Scripts\python.exe -m alembic init migrations",
    ),
    (
        "Apply migration",
        r".\venv\Scripts\python.exe -m alembic upgrade head",
    ),
    (
        "Run tests",
        r".\venv\Scripts\python.exe -m pytest -v",
    ),
    (
        "Start API",
        r".\venv\Scripts\python.exe -m uvicorn src.main:app --host 127.0.0.1 --port 8000",
    ),
    (
        "Open Swagger",
        "Browserలో http://127.0.0.1:8000/docs open చేయండి.",
    ),
]
for heading, command in steps:
    p = doc.add_paragraph()
    p.add_run(heading + "\n").bold = True
    p.add_run(command)

doc.add_heading("4. Implemented API", level=2)
api_table = doc.add_table(rows=1, cols=4)
api_table.style = "Table Grid"
for cell, text in zip(api_table.rows[0].cells, ["Method", "Endpoint", "Purpose", "Success"]):
    cell.text = text

rows = [
    ("POST", "/users", "Create learner requester", "201"),
    ("POST", "/tickets", "Create ticket", "201"),
    ("GET", "/tickets", "List/filter/page tickets", "200"),
    ("GET", "/tickets/{id}", "Get one ticket", "200"),
    ("PATCH", "/tickets/{id}", "Partial update", "200"),
    ("PUT", "/tickets/{id}", "Replace/update ticket", "200"),
    ("DELETE", "/tickets/{id}", "Delete ticket", "204"),
]
for values in rows:
    cells = api_table.add_row().cells
    for cell, text in zip(cells, values):
        cell.text = text

doc.add_heading("5. Test Data Used", level=2)
test_table = doc.add_table(rows=1, cols=3)
test_table.style = "Table Grid"
for cell, text in zip(test_table.rows[0].cells, ["Field", "Value", "Screenshot Step"]):
    cell.text = text
for values in [
    ("Name", "bhagi", "POST /users request"),
    ("Email", "nbhagi@gmail.com", "POST /users request"),
    ("Title", "Laptop issue", "POST /tickets request"),
    ("Description", "Laptop does not start", "POST /tickets request"),
    ("Priority", "high", "POST /tickets request"),
]:
    cells = test_table.add_row().cells
    for cell, text in zip(cells, values):
        cell.text = text

doc.add_heading("6. Required Screenshots for Final Document", level=2)
screenshots = [
    ("Screenshot 1 - Project Structure",
     "VS Code Explorer open చేసి src, tests, migrations, alembic.ini, README.md visible చూడాలి."),
    ("Screenshot 2 - Virtual Environment and Packages",
     "Terminalలో virtual environment active అని, FastAPI/SQLAlchemy/Alembic packages installed అని చూపాలి."),
    ("Screenshot 3 - Migration Applied",
     "alembic upgrade head మరియు alembic current output రెండు visible చేయాలి."),
    ("Screenshot 4 - Swagger API List",
     "/docs page open చేసి POST /users, GET/POST/PATCH/PUT/DELETE /tickets visible capture చేయాలి."),
    ("Screenshot 5 - Create User",
     "Swaggerలో POST /users execute చేసి name=bhagi, email=nbhagi@gmail.com body మరియు 201 response చూపాలి."),
    ("Screenshot 6 - Create Ticket",
     "POST /tickets execute చేసి valid JSON body మరియు 201 Created response చూపాలి."),
    ("Screenshot 7 - Validation Error",
     "Invalid priority లేదా missing title పంపి 422 Problem Details JSON response capture చేయాలి."),
    ("Screenshot 8 - Ticket Not Found",
     "Non-existing ticket ID GET చేసి 404 Ticket not found JSON capture చేయాలి."),
    ("Screenshot 9 - Pagination and Filter",
     "GET /tickets page=1&page_size=10&priority=high execute చేసి filtered 200 response capture చేయాలి."),
    ("Screenshot 10 - Patch Ticket",
     "PATCH /tickets/{id} body=status=in_progress మరియు updated 200 response capture చేయాలి."),
    ("Screenshot 11 - Delete Ticket",
     "DELETE /tickets/{id} execute చేసి 204 status capture చేయాలి."),
    ("Screenshot 12 - pytest Result",
     "Terminalలో pytest -v run చేసి 2 passed result capture చేయాలి."),
]
for heading, description in screenshots:
    doc.add_heading(heading, level=3)
    doc.add_paragraph(description)
    table = doc.add_table(rows=1, cols=1)
    table.style = "Table Grid"
    table.rows[0].cells[0].text = "[PASTE SCREENSHOT HERE]"
    table.rows[0].height = Inches(2.5)

doc.add_heading("7. Commands Used", level=2)
commands = [
    r".\venv\Scripts\python.exe -m alembic upgrade head",
    r".\venv\Scripts\python.exe -m alembic current",
    r".\venv\Scripts\python.exe -m pytest -v",
    r".\venv\Scripts\python.exe -m uvicorn src.main:app --reload",
]
for command in commands:
    doc.add_paragraph(command)

doc.add_heading("8. Pass/Fail Checklist", level=2)
checklist = [
    "API Swagger docs open అవుతుంది.",
    "POST /users bhagi user create అవుతుంది.",
    "Ticket create 201 వస్తుంది.",
    "Invalid payload 422 వస్తుంది.",
    "Missing ticket 404 వస్తుంది.",
    "Pagination/filter 200 results ఇస్తుంది.",
    "PATCH and DELETE work అవుతాయి.",
    "Alembic current 0001 (head) చూపుతుంది.",
    "pytest 2 tests pass అవుతాయి.",
]
for item in checklist:
    doc.add_paragraph("[ ] " + item)

doc.add_heading("9. Verification Status", level=2)
status_table = doc.add_table(rows=1, cols=2)
status_table.style = "Table Grid"
status_table.rows[0].cells[0].text = "Item"
status_table.rows[0].cells[1].text = "Result"
for values in [
    ("Alembic migration", "Verified: 0001 (head)"),
    ("Integration tests", "Verified: 2 passed"),
    ("User created", "bhagi | nbhagi@gmail.com"),
    ("Swagger UI", "Verified on http://127.0.0.1:8000/docs"),
]:
    cells = status_table.add_row().cells
    for cell, text in zip(cells, values):
        cell.text = text

doc.save(OUT)
print(OUT)
