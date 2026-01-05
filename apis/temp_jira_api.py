# Temp Jira Api.Py


from jira import JIRA
import os

def connect_jira():
    return JIRA(
        server=os.getenv("JIRA_URL"),
        basic_auth=(os.getenv("JIRA_USERNAME"), os.getenv("JIRA_API_TOKEN"))
    )

def fetch_new_tickets(jira):
    jql = 'project = PRIVACY AND status = "New" ORDER BY created DESC'
    return jira.search_issues(jql)

def update_ticket_status(jira, ticket_id, status):
    issue = jira.issue(ticket_id)
    issue.update(fields={"status": {"name": status}})

def add_ticket_comment(jira, ticket_id, comment):
    jira.add_comment(ticket_id, comment)

def post_risk_summary(jira, ticket_id, assessment, risks):
    comment = f" Privacy Assessment Completed:\n\n"
    comment += f"**Assessment Summary:**\n{assessment}\n\n"
    comment += "**Identified Risks:**\n" + "\n".join(f"- {r}" for r in risks)
    jira.add_comment(ticket_id, comment)
    print(f" Posted summary to Jira ticket {ticket_id}")