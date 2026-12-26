
from fastapi import FastAPI, HTTPException, status

from app.schemas import (
    TicketCreate,
    TicketResponse,
    TicketStatusUpdate
)

from app.ticket_service import create_ticket
from app.storage import (
    save_ticket,
    load_tickets,
    get_ticket_by_id,
    update_ticket_status
)


app = FastAPI(
    title="Enterprise AI Support Copilot",
    description="Customer support ticket management API",
    version="1.0.0"
)


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "Enterprise AI Support Copilot"
    }


@app.post(
    "/tickets",
    response_model=TicketResponse,
    status_code=status.HTTP_201_CREATED
)
def create_new_ticket(request: TicketCreate):

    tickets = load_tickets()

    ticket_id = max(
        (ticket["ticket_id"] for ticket in tickets),
        default=1000
    ) + 1

    try:
        ticket = create_ticket(
            ticket_id,
            request.customer_name,
            request.description
        )

        save_ticket(ticket)

        return ticket

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )


@app.get("/tickets")
def get_all_tickets():

    return load_tickets()


@app.get(
    "/tickets/{ticket_id}",
    response_model=TicketResponse
)
def get_single_ticket(ticket_id: int):

    ticket = get_ticket_by_id(ticket_id)

    if ticket is None:
        raise HTTPException(
            status_code=404,
            detail="Ticket not found"
        )

    return ticket


@app.patch(
    "/tickets/{ticket_id}",
    response_model=TicketResponse
)
def change_ticket_status(
    ticket_id: int,
    request: TicketStatusUpdate
):

    updated_ticket = update_ticket_status(
        ticket_id,
        request.status
    )

    if updated_ticket is None:
        raise HTTPException(
            status_code=404,
            detail="Ticket not found"
        )

    return updated_ticket
