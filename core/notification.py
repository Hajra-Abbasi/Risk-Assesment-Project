# Notification.Py

'''Module description.'''


from apis.temp_jira_api import post_risk_summary, connect_jira

def notify_jira(ticket_id, assessment, risks):
    jira = connect_jira()
    post_risk_summary(jira, ticket_id, assessment, risks)
