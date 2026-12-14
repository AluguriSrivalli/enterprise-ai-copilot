
print("================================")
print(" ENTERPRISE SUPPORT TICKET SYSTEM")
print("================================")

customer_name = input("Enter customer name: ")

ticket_description = input("Describe your issue: ")

# Convert text to lowercase
ticket = ticket_description.lower()

# Classify the ticket
if "payment" in ticket or "billing" in ticket or "invoice" in ticket:
    category = "Billing"

elif "login" in ticket or "password" in ticket or "account" in ticket:
    category = "Account Access"

elif "error" in ticket or "bug" in ticket or "crash" in ticket:
    category = "Technical Issue"

else:
    category = "General Inquiry"

# Display ticket details
print("\n========== TICKET SUMMARY ==========")
print("Customer:", customer_name)
print("Description:", ticket_description)
print("Category:", category)
print("Status: Open")
print("====================================")
