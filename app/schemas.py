
from typing import Literal

from pydantic import BaseModel, Field


class TicketCreate(BaseModel):
    customer_name: str = Field(
        min_length=1,
        max_length=100
    )

    description: str = Field(
        min_length=1,
        max_length=2000
    )


class TicketResponse(BaseModel):
    ticket_id: int
    customer_name: str
    description: str
    category: str
    priority: str
    status: str
    created_at: str | None = None


class TicketStatusUpdate(BaseModel):
    status: Literal[
        "Open",
        "In Progress",
        "Resolved",
        "Closed"
    ]
