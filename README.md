# Day 10 - Ticket API

A FastAPI + SQLAlchemy persistent Ticket API built for the Day 10 backend lab.

## Setup

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Run

```powershell
uvicorn src.main:app --reload
```

Open `http://127.0.0.1:8000/docs`.

## Test

```powershell
pytest -v
```

## API

- `GET /tickets` - paginate/filter by status and priority
- `GET /tickets/{id}` - get one ticket
- `POST /tickets` - create (201)
- `PUT /tickets/{id}` - replace
- `PATCH /tickets/{id}` - partial update
- `DELETE /tickets/{id}` - delete (204)

Validation failures and missing tickets use machine-readable JSON error bodies.
