
import logging
import os
import secrets

from typing import Literal

from fastapi import (
    Depends,
    FastAPI,
    Header,
    HTTPException,
    Query,
    status,
)

from app.schemas import (
    TicketCreate,
    TicketResponse,
    TicketStatusUpdate,
)
from app.ticket_service import create_ticket
from app.storage import (
    save_ticket,
    load_tickets,
    get_ticket_by_id,
    update_ticket_status,
)


# Configure application logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)

logger = logging.getLogger(__name__)


app = FastAPI(
    title="Enterprise AI Support Copilot",
    description="Customer support ticket management API",
    version="1.1.0",
)


# Authentication dependency
def verify_api_key(
    x_api_key: str | None = Header(default=None),
):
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
def create_new_ticket(request: TicketCreate):
    tickets = load_tickets()

    ticket_id = max(
        (ticket["ticket_id"] for ticket in tickets),
        default=1000,
    ) + 1

    try:
        ticket = create_ticket(
            ticket_id,
            request.customer_name,
            request.description,
        )

        save_ticket(ticket)

        logger.info("Created ticket %s", ticket_id)
        return ticket

    except ValueError as error:
        logger.warning("Ticket creation rejected: %s", error)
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
    status_filter: Literal[
        "Open", "In Progress", "Resolved", "Closed"
    ] | None = None,
    priority_filter: Literal[
        "High", "Medium", "Low"
    ] | None = None,
):
    tickets = load_tickets()

    if status_filter:
        tickets = [
            ticket for ticket in tickets
            if ticket["status"] == status_filter
        ]

    if priority_filter:
        tickets = [
            ticket for ticket in tickets
            if ticket["priority"] == priority_filter
        ]

    total = len(tickets)
    paginated_tickets = tickets[skip:skip + limit]

    logger.info(
        "Listed tickets: total=%s skip=%s limit=%s",
        total,
        skip,
        limit,
    )

    return {
        "total": total,
        "skip": skip,
        "limit": limit,
        "tickets": paginated_tickets,
    }


@app.get(
    "/tickets/{ticket_id}",
    response_model=TicketResponse,
    dependencies=[Depends(verify_api_key)],
)
def get_single_ticket(ticket_id: int):
    ticket = get_ticket_by_id(ticket_id)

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
):
    updated_ticket = update_ticket_status(
        ticket_id,
        request.status,
    )

    if updated_ticket is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Ticket not found",
        )

    logger.info(
        "Updated ticket %s to status %s",
        ticket_id,
        request.status,
    )

    return updated_ticket
