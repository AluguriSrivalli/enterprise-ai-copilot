
import logging
from contextlib import asynccontextmanager

from fastapi import (
    Depends,
    FastAPI,
    Header,
    HTTPException,
    Query,
    status,
)
from sqlalchemy.orm import Session

from app.database import Base, engine, get_db
from app import models
from app.classifier import classify_ticket, determine_priority
from app.schemas import (
    TicketCreate,
    TicketResponse,
    TicketStatusUpdate,
)


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Learning-project setup: create tables if they do not exist.
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title="Enterprise AI Support Copilot",
    description="Customer support ticket management API",
    version="2.0.0",
    lifespan=lifespan,
)


def verify_api_key(
    x_api_key: str | None = Header(default=None),
):
    import os
    import secrets

    expected_key = os.getenv("COPILOT_API_KEY")

    if not expected_key:
        logger.error("API key is not configured")
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="API authentication is not configured",
        )

    if not x_api_key or not secrets.compare_digest(
        x_api_key,
        expected_key,
    ):
        logger.warning("Rejected request with invalid API key")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or missing API key",
        )


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "Enterprise AI Support Copilot",
    }


@app.post(
    "/tickets",
    response_model=TicketResponse,
    status_code=status.HTTP_201_CREATED,
    dependencies=[Depends(verify_api_key)],
)
def create_new_ticket(
    request: TicketCreate,
    db: Session = Depends(get_db),
):
    try:
        ticket = models.Ticket(
            customer_name=request.customer_name.strip(),
            description=request.description.strip(),
            category=classify_ticket(request.description),
            priority=determine_priority(request.description),
            status="Open",
        )

        if not ticket.customer_name or not ticket.description:
            raise ValueError("Customer name and description cannot be empty")

        db.add(ticket)
        db.commit()
        db.refresh(ticket)

        logger.info("Created ticket %s", ticket.ticket_id)
        return ticket

    except ValueError as error:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error),
        )


@app.get(
    "/tickets",
    dependencies=[Depends(verify_api_key)],
)
def get_all_tickets(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=10, ge=1, le=100),
    status_filter: str | None = None,
    priority_filter: str | None = None,
    db: Session = Depends(get_db),
):
    query = db.query(models.Ticket)

    if status_filter:
        query = query.filter(models.Ticket.status == status_filter)

    if priority_filter:
        query = query.filter(models.Ticket.priority == priority_filter)

    total = query.count()

    tickets = (
        query.order_by(models.Ticket.ticket_id.asc())
        .offset(skip)
        .limit(limit)
        .all()
    )

    return {
        "total": total,
        "skip": skip,
        "limit": limit,
        "tickets": tickets,
    }


@app.get(
    "/tickets/{ticket_id}",
    response_model=TicketResponse,
    dependencies=[Depends(verify_api_key)],
)
def get_single_ticket(
    ticket_id: int,
    db: Session = Depends(get_db),
):
    ticket = db.query(models.Ticket).filter(
        models.Ticket.ticket_id == ticket_id
    ).first()

    if ticket is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Ticket not found",
        )

    return ticket


@app.patch(
    "/tickets/{ticket_id}",
    response_model=TicketResponse,
    dependencies=[Depends(verify_api_key)],
)
def change_ticket_status(
    ticket_id: int,
    request: TicketStatusUpdate,
    db: Session = Depends(get_db),
):
    ticket = db.query(models.Ticket).filter(
        models.Ticket.ticket_id == ticket_id
    ).first()

    if ticket is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Ticket not found",
        )

    ticket.status = request.status

    db.commit()
    db.refresh(ticket)

    logger.info(
        "Updated ticket %s to status %s",
        ticket_id,
        request.status,
    )

    return ticket
