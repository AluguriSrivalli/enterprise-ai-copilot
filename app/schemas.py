
from typing import Literal

from pydantic import BaseModel, Field


from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field
from typing import Literal


class TicketCreate(BaseModel):
    customer_name: str = Field(min_length=1, max_length=100)
    description: str = Field(min_length=1, max_length=2000)


class TicketResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    ticket_id: int
    customer_name: str
    description: str
    category: str
    priority: str
    status: str
    created_at: datetime


class TicketStatusUpdate(BaseModel):
    status: Literal["Open", "In Progress", "Resolved", "Closed"]


