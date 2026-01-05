# Monitoring Agent.Py

'''Module description.'''


import json
import os
from datetime import datetime, timedelta
from core.risk_register import load_risk_register
from apis.temp_dash_api import send_to_dashboard
from dotenv import load_dotenv

load_dotenv()

def run_monitoring_agent():
    register_path = "privacy_risk_automation/risk_register.json"
    
    if not os.path.exists(register_path):
        print(" No risk register found.")
        return
    
    register = load_risk_register()

    total = len(register)
    no_risk = [tid for tid, entry in register.items() if not entry["risks"]]

    # Outdated tickets (older than 7 days)
    outdated = []
    for tid, entry in register.items():
        if "timestamp" in entry:
            ticket_time = datetime.fromisoformat(entry["timestamp"])
            if datetime.now() - ticket_time > timedelta(days=7):
                outdated.append(tid)

    print(" MONITORING REPORT")
    print(f"Total tickets assessed: {total}")
    print(f"Tickets with no risks: {len(no_risk)}")
    print(f"Stale (7+ day old) tickets: {len(outdated)}")

    if no_risk:
        print(" Tickets with no risks found:")
        for tid in no_risk:
            print(f" - {tid}")

    if outdated:
        print(" Stale tickets needing follow-up:")
        for tid in outdated:
            print(f" - {tid}")
    
    # Send to dashboard
    DASHBOARD_ENDPOINT = os.getenv("DASHBOARD_ENDPOINT", "http://localhost:8000/api/update")
    dashboard_payload = {
        "timestamp": datetime.now().isoformat(),
        "total_tickets": total,
        "tickets_with_no_risks": len(no_risk),
        "no_risk_ticket_ids": no_risk,
        "stale_tickets": outdated,
    }
    send_to_dashboard(dashboard_payload, DASHBOARD_ENDPOINT)

