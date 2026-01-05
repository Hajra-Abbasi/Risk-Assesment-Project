# Risk Agent.Py

'''Module description.'''


from langchain.chat_models import ChatOpenAI
from langchain.schema import SystemMessage, HumanMessage
from dotenv import load_dotenv

load_dotenv()
llm = ChatOpenAI(model="gpt-4", temperature=0)

def extract_risk_categories(assessment_summary: str) -> list:
    prompt = [
        SystemMessage(content="You are a privacy risk expert. Based on the summary, identify specific privacy risks."),
        HumanMessage(content=f"""
        Summary: {assessment_summary}
        
        Extract and return a list of concrete risk categories. Examples include:
        - Unencrypted PII
        - Missing DPA
        - Cross-border data transfer
        - Excessive data collection
        - Lack of retention policy
        - Third-party cloud exposure
        - Inadequate user consent
        """)
    ]

    response = llm(prompt)
    return [line.strip("-• ") for line in response.content.split("\n") if line.strip()]
