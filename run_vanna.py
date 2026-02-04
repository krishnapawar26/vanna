import uvicorn
from fastapi import FastAPI
from vanna.core.agent.agent import Agent
from vanna.servers.base.chat_handler import ChatHandler
from vanna.servers.fastapi.routes import register_chat_routes
from vanna.integrations.mock.llm import MockLlmService
from vanna.integrations.sqlite.sql_runner import SqliteRunner
from vanna.integrations.local.agent_memory.in_memory import DemoAgentMemory
from vanna.core.registry import ToolRegistry
from vanna.tools.run_sql import RunSqlTool
from vanna.core.user.resolver import UserResolver
from vanna.core.user.models import User
from vanna.core.user.request_context import RequestContext

# Define a simple user resolver
class SimpleUserResolver(UserResolver):
    async def resolve_user(self, request_context: RequestContext) -> User:
        return User(
            id="admin",
            email="admin@example.com",
            group_memberships=["admin"]
        )

# Initialize components
llm = MockLlmService()
# Customize the mock response to be a SQL query
llm.set_response("SELECT * FROM users")

memory = DemoAgentMemory()
runner = SqliteRunner("dummy.db")

registry = ToolRegistry()
# Register the SQL tool
registry.register_local_tool(RunSqlTool(runner), [])

user_resolver = SimpleUserResolver()

# Initialize Agent
agent = Agent(
    llm_service=llm,
    tool_registry=registry,
    user_resolver=user_resolver,
    agent_memory=memory
)

# Initialize ChatHandler
chat_handler = ChatHandler(agent)

# Setup FastAPI
app = FastAPI()
register_chat_routes(app, chat_handler)

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
