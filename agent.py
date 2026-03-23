from agno.agent import Agent
from agno.models.anthropic import Claude
from dotenv import load_dotenv
from agno.db.sqlite import SqliteDb

load_dotenv()

# Claude Sonnet 4.6
llm = Claude(id="claude-sonnet-4-6")

db=SqliteDb(db_file="chat_history.db")

#tools
def add_key_point(run_context: RunContext, point: str)->str:
agent = Agent(
    name="my_agent",
    model=llm,
    db=db,
    session_id="1",
    user_id="user1",
    add_history_to_context=True,
    num_history_runs=3,
    markdown=True,
    stream=True
)

agent.print_response(
    "Generate a 200 word summary on the current scenario of GenAI with heading"
)

agent.print_response(
    "what topic are we talking about?"
)