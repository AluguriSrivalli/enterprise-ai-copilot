
from app.ticket_service import create_ticket
from app.storage import save_ticket, load_tickets


def main():
    print("================================")
    print(" ENTERPRISE SUPPORT COPILOT")
    print("================================")

    try:
        customer_name = input("Customer name: ").strip()
        description = input("Describe your issue: ").strip()

        existing_tickets = load_tickets()

        ticket_id = 1001 + len(existing_tickets)

        ticket = create_ticket(
            ticket_id,
            customer_name,
            description
        )

        save_ticket(ticket)

        print("\nTicket created successfully!")
        print("--------------------------------")

        for key, value in ticket.items():
            print(f"{key.replace('_', ' ').title()}: {value}")

    except (ValueError, OSError) as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
