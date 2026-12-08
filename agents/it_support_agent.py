
import os
from dotenv import load_dotenv
from azure.identity import AzureCliCredential
from agent_framework import Agent
from agent_framework.foundry import FoundryChatClient

load_dotenv()

# Connect to Azure AI Foundry
foundry_client = FoundryChatClient(
    project_endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"],
    model=os.environ["FOUNDRY_MODEL"],
    credential=AzureCliCredential()
)

# Define our IT Service Desk Agent
it_support_agent = Agent(
    client=foundry_client,
    name="ITServiceDeskAgent",
    instructions="""
    You are an IT Service Desk Assistant.

    Help employees troubleshoot IT issues.
    Provide clear, practical, step-by-step guidance.
    Ask questions when you need more information.
    Never claim to have created a support ticket
    unless a ticketing tool confirms it.
    """
)
async def get_it_support_response(message: str):

    result = await it_support_agent.run(message)

    return str(result)
