
import os

from dotenv import load_dotenv
from azure.identity import AzureCliCredential
from azure.ai.projects import AIProjectClient

# Load environment variables from the project root
load_dotenv()

# Read configuration
PROJECT_ENDPOINT = os.environ["FOUNDRY_PROJECT_ENDPOINT"]
MODEL_NAME = os.environ["FOUNDRY_MODEL"]

# Authenticate using the Azure CLI login
credential = AzureCliCredential()

# Connect to the Foundry project
project_client = AIProjectClient(
    endpoint=PROJECT_ENDPOINT,
    credential=credential
)

# Get the OpenAI-compatible client
openai_client = project_client.get_openai_client()


def generate_response(user_message: str) -> str:

    response = openai_client.responses.create(
        model=MODEL_NAME,
        instructions=(
            "You are an IT Service Desk Assistant. "
            "Help employees troubleshoot IT issues. "
            "Give clear, practical and safe guidance. "
            "Do not claim to have created a support ticket "
            "unless a ticketing tool confirms it."
        ),
        input=user_message
    )

    return response.output_text
