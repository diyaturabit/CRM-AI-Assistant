from schemas.tickets import CreateTicketInput
from tools.ticket_tools import create_ticket_tool
from conversation.ticket_context import ticket_context
from conversation.ticket_extract import extract_ticket_field
import asyncio
REQUIRED_FIELDS=["email","title","priority"]

def missing_fields(context: dict) -> list:
    return [
        f for f in REQUIRED_FIELDS
        if f not in context or not context.get(f)
    ]

def ask_for_missing(missing:list)->str:
    prompts={
        "email":"email address",
        "title":"ticket title",
        "priority":"priority (Low / Medium / High)"
    }
    return "Please provide " + ", ".join(prompts[m] for m in missing)

async def handle_user_input(user_text: str):
    extracted = extract_ticket_field(user_text)
    ticket_context.update(extracted)

    missing = missing_fields(ticket_context)
    if missing:
        return ask_for_missing(missing)

    ticket_data = CreateTicketInput(
        email=ticket_context["email"],
        title=ticket_context["title"],
        priority=ticket_context["priority"],
        description=ticket_context.get("description")
    )

    print(f"📡 Calling create_ticket_tool",ticket_data)
    await create_ticket_tool(ticket_data)

    ticket_context.clear()
    return "🎉 Ticket created successfully!"
