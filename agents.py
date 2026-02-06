from langchain.agents import create_agent
from langgraph.prebuilt import create_react_agent
from langchain_core.tools import StructuredTool
from prompts import ticket_prompt
from llm import llm
from schemas.tickets import CreateTicketInput
from tools.ticket_tools import create_ticket_tool


create_ticket = StructuredTool.from_function(
    func=create_ticket_tool,
    name="create_ticket",
    description=(
        "Create a support ticket. "
        "Required fields: email, title, description, priority. "
        "If any field is missing, ask the user for it."
    ),
    args_schema=CreateTicketInput
)
print(f"Create tickets:",create_ticket)
tools = [create_ticket]


agent_executor = create_react_agent(
    llm,          # ← model (POSITIONAL)
    tools,        # ← tools
    prompt=ticket_prompt # ← prompt
)
