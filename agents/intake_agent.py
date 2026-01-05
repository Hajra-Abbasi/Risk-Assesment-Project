# Intake Agent.Py

'''Module description.'''


from apis.temp_jira_api import connect_jira, fetch_new_tickets
from core.intake_analysis import analyze_intake_responses
from agents.assessment_agent import run_assessment_agent
from dotenv import load_dotenv
load_dotenv()

def run_intake_agent():
    jira = connect_jira()
    tickets = fetch_new_tickets(jira)

    for ticket in tickets:
        details = {
            "id": ticket.key,
            "summary": ticket.fields.summary,
            "description": ticket.fields.description
        }

        outcome = analyze_intake_responses(details)
        details["classification"] = outcome

        print(f"[{ticket.key}] → Classified as: {outcome}")

        if outcome in ["PIA", "DPR"]:
            run_assessment_agent(details)
        print(f"[{ticket.key}] → Classified as: {outcome}")
