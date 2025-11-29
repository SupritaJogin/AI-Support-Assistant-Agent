import json
import os
from datetime import datetime
import uuid

TICKET_FILE = "data/tickets.json"

def create_ticket(question, answer):
    ticket_id = str(uuid.uuid4())[:8]

    ticket_data = {
        "ticket_id": ticket_id,
        "question": question,
        "answer": answer,
        "status": "Open",
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    if not os.path.exists(TICKET_FILE):
        with open(TICKET_FILE, "w") as f:
            json.dump([], f)

    with open(TICKET_FILE, "r+") as f:
        data = json.load(f)
        data.append(ticket_data)
        f.seek(0)
        json.dump(data, f, indent=4)

    return ticket_id
