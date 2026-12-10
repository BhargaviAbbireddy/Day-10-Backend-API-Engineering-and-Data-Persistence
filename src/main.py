from fastapi import FastAPI, HTTPException, Query, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from sqlalchemy import select
from sqlalchemy.orm import Session

from fastapi import Depends

from .database import Base, engine, get_db
from .models import Ticket, User
from .schemas import TicketCreate, TicketResponse, TicketUpdate, UserCreate, UserResponse

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Day 10 Ticket API", version="1.0")


class TaskNotFound(Exception):
    def __init__(self, ticket_id: int):
        self.ticket_id = ticket_id


@app.exception_handler(TaskNotFound)
async def task_not_found_handler(request: Request, exc: TaskNotFound) -> JSONResponse:
    del request
    return JSONResponse(
        status_code=404,
        content={
            "type": "https://example.com/problems/ticket-not-found",
            "title": "Ticket not found",
            "status": 404,
            "detail": f"Ticket {exc.ticket_id} does not exist",
        },
    )


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    del request
    del exc
    return JSONResponse(
        status_code=422,
        content={
            "type": "https://example.com/problems/validation-error",
            "title": "Validation error",
            "status": 422,
            "detail": "One or more request fields are invalid",
        },
    )


def get_ticket_or_404(db: Session, ticket_id: int) -> Ticket:
    ticket = db.get(Ticket, ticket_id)
    if ticket is None:
        raise TaskNotFound(ticket_id)
    return ticket


@app.post("/users", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(payload: UserCreate, db: Session = Depends(get_db)) -> User:
    existing = db.scalar(select(User).where(User.email == payload.email))
    if existing:
        raise HTTPException(status_code=409, detail="Email already exists")
    user = User(**payload.model_dump())
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


@app.get("/tickets", response_model=list[TicketResponse])
def list_tickets(
    db: Session = Depends(get_db),
    status_filter: str | None = Query(default=None, alias="status"),
    priority: str | None = None,
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=10, ge=1, le=100),
) -> list[Ticket]:
    stmt = select(Ticket)
    if status_filter:
        stmt = stmt.where(Ticket.status == status_filter)
    if priority:
        stmt = stmt.where(Ticket.priority == priority)
    stmt = stmt.offset((page - 1) * page_size).limit(page_size)
    return list(db.scalars(stmt))


@app.get("/tickets/{ticket_id}", response_model=TicketResponse)
def get_ticket(ticket_id: int, db: Session = Depends(get_db)) -> Ticket:
    return get_ticket_or_404(db, ticket_id)


@app.post(
    "/tickets",
    response_model=TicketResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_ticket(payload: TicketCreate, db: Session = Depends(get_db)) -> Ticket:
    if db.get(User, payload.requester_id) is None:
        raise HTTPException(
            status_code=422,
            detail="requester_id must refer to an existing user",
        )
    ticket = Ticket(**payload.model_dump())
    db.add(ticket)
    db.commit()
    db.refresh(ticket)
    return ticket


@app.patch("/tickets/{ticket_id}", response_model=TicketResponse)
def patch_ticket(
    ticket_id: int,
    payload: TicketUpdate,
    db: Session = Depends(get_db),
) -> Ticket:
    ticket = get_ticket_or_404(db, ticket_id)
    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(ticket, field, value)
    db.commit()
    db.refresh(ticket)
    return ticket


@app.put("/tickets/{ticket_id}", response_model=TicketResponse)
def put_ticket(
    ticket_id: int,
    payload: TicketCreate,
    db: Session = Depends(get_db),
) -> Ticket:
    ticket = get_ticket_or_404(db, ticket_id)
    if db.get(User, payload.requester_id) is None:
        raise HTTPException(status_code=422, detail="requester_id must exist")
    for field, value in payload.model_dump().items():
        setattr(ticket, field, value)
    ticket.status = "open"
    db.commit()
    db.refresh(ticket)
    return ticket


@app.delete("/tickets/{ticket_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_ticket(ticket_id: int, db: Session = Depends(get_db)) -> None:
    ticket = get_ticket_or_404(db, ticket_id)
    db.delete(ticket)
    db.commit()
