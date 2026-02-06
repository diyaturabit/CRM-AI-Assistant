import httpx
from auth.tokens import get_project_token
from schemas.tickets import CreateTicketInput, CreateTicketOutput

TICKET_API_URL = "http://192.168.1.70:8000/sync_tickets/create_tickets"


async def create_ticket_tool(data: CreateTicketInput) -> CreateTicketOutput:
    print("🔥 PROJECT-2 API FUNCTION HIT")
    print("📤 Payload:", data.dict())
    token = await get_project_token()

    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }

    async with httpx.AsyncClient(timeout=30) as client:
        response = await client.post(
            TICKET_API_URL,
            json={"payload": data.dict()},
            headers=headers
        )
    print("🚀 Sending payload to Project-2:", data.dict())

    response.raise_for_status()
    result = response.json()

    return CreateTicketOutput(
        ticket_id=result["internal_ticket_db_id"],
        message="Ticket created successfully via Bot"
    )
