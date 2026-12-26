
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


def create_customer_ticket(customer_name: str):
    logger.info("Creating ticket for customer: %s", customer_name)

    if not customer_name.strip():
        logger.error("Customer name is empty.")
        raise ValueError("Customer name cannot be empty.")

    logger.info("Ticket created successfully.")


create_customer_ticket("Valli")
