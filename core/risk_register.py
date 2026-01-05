# Risk Register.Py

'''Module description.'''

# risk_register.py

import json
import os
from datetime import datetime

REGISTER_PATH = "privacy_risk_automation/risk_register.json"

def load_risk_register():
    if not os.path.exists(REGISTER_PATH):
        return {}
    with open(REGISTER_PATH, "r") as f:
        return json.load(f)

def save_risk_register(register):
    with open(REGISTER_PATH, "w") as f:
        json.dump(register, f, indent=4)

def add_ticket_to_register(ticket_id, classification, assessment, risks):
    register = load_risk_register()
    
    register[ticket_id] = {
        "classification": classification,
        "assessment": assessment,
        "risks": risks,
        "timestamp": datetime.now().isoformat()
    }

    save_risk_register(register)
    print(f"Ticket {ticket_id} saved to risk register.")
