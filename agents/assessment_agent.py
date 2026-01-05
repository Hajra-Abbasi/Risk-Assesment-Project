# Assessment Agent.Py

'''Module description.'''

# assessment_agent.py

'''Module description.'''

from langchain.chat_models import ChatOpenAI
from langchain.schema import SystemMessage, HumanMessage
from agents.risk_agent import extract_risk_categories
from core.risk_register import add_ticket_to_register
from core.notification import notify_jira
from dotenv import load_dotenv
import os

load_dotenv()
llm = ChatOpenAI(model="gpt-4", temperature=0)

def run_assessment_agent(ticket):
    if ticket["classification"] not in ["PIA", "DPR"]:
        return None  

    prompt = [
        SystemMessage(content="You are a privacy expert. Analyze the intake ticket and extract concerns."),
        HumanMessage(content=f"""
        Ticket Summary: {ticket['summary']}
        Ticket Description: {ticket['description']}
        
        Please:
        1. Identify key privacy concerns.
        2. Highlight whether DPIA (PIA) or DPR is needed.
        3. Return a short structured assessment summary.
        """)
    ]

    response = llm(prompt)
    assessment = response.content
    print(f"[{ticket['id']}] Assessment:\n{assessment}\n")

    # Extract risk categories using Risk Agent
    risks = extract_risk_categories(assessment)
    print(f"[{ticket['id']}] Identified Risks:\n- " + "\n- ".join(risks))

    # Save to risk register
    add_ticket_to_register(
        ticket_id=ticket["id"],
        classification=ticket["classification"],
        assessment=assessment,
        risks=risks
    )

    return risks

    # Post notification to Jira
    notify_jira(ticket["id"], assessment, risks)
