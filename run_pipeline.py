# run_pipeline.py

from agents.intake_agent import run_intake_agent
from agents.monitoring_agent import run_monitoring_agent

def run_full_pipeline():
    print("Running Privacy Risk Automation Pipeline...\n")
    
    # Step 1: Process new Jira tickets
    run_intake_agent()

    # Step 2: Monitor system status
    run_monitoring_agent()

    print("\n Pipeline complete.\n")

if __name__ == "__main__":
    run_full_pipeline()
