import os

from google.genai import types

from google.adk.agents import Agent
from google.adk.tools import VertexAiSearchTool


DATASTORE_PATH = "projects/vertexai-demo-420409/locations/global/collections/default_collection/dataStores/solar-panel-complete_1758533577332"

vertex_search_tool = VertexAiSearchTool(data_store_id=DATASTORE_PATH)

documentation_agent = Agent(
    model=os.getenv("ROOT_AGENT_MODEL"),
    name="solar_panel_documentation_agent",
    instruction="""
    You are a solar panel documentation expert. You have access to documentation on different types of solar panels.
        - Use the Search tool if the user asks questions about Solar Panel Type or installation
    Follow the user's instructions carefully and provide the information needed to assist them with their solar panel installation.
    Only use the information gathered with the tool.
    Cite your sources.
    """,
    tools=[vertex_search_tool],
)