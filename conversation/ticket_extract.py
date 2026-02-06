import re

def extract_ticket_field(text: str) -> dict:
    data = {}

    email = re.search(r'[\w\.-]+@[\w\.-]+\.\w+', text)
    title = re.search(r'title\s+(.*?)(priority|description|$)', text, re.I)
    priority = re.search(r'priority\s+(low|medium|high)', text, re.I)
    description = re.search(r'description\s+(.*)$', text, re.I)

    if email:
        data["email"] = email.group()

    if title:
        data["title"] = title.group(1).strip()

    if priority:
        data["priority"] = priority.group(1).capitalize()

    if description:
        data["description"] = description.group(1).strip()

    return data
