# Intake Analysis.Py

'''Module description.'''

def analyze_intake_responses(ticket_dict):
    description = ticket_dict.get("description", "").lower()
    sensitive = any(word in description for word in ["pii", "biometric", "personal", "encrypted"])
    new_processing = "new system" in description or "new process" in description

    if sensitive and new_processing:
        return "PIA"
    elif sensitive:
        return "DPR"
    else:
        return "NONE"

