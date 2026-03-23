from agno.agent import Agent
from agno.models.anthropic import Claude
from dotenv import load_dotenv
from agno.db.sqlite import SqliteDb
from agno.run import RunContext

load_dotenv()

# DB
db = SqliteDb(db_file="session_state_db/shopping.db")

session_id = "1"
user_id = "user_A"

# Model
llm = Claude(id="claude-sonnet-4-6")


# ✅ TOOL (IMPORTANT FIX: reassign, not append)
def add_item(run_context: RunContext, item: str) -> str:
    """Add an item to the shopping list"""

    state = run_context.session_state

    # Initialize safely
    if "shopping_list" not in state:
        state["shopping_list"] = []

    # ✅ CRITICAL FIX → DO NOT mutate in-place
    updated_list = state["shopping_list"] + [item]
    state["shopping_list"] = updated_list

    return f"shopping list: {state['shopping_list']}"


# ✅ AGENT (NO DEFAULT STATE HERE)
agent = Agent(
    name="my_agent",
    model=llm,
    db=db,
    session_id=session_id,
    user_id=user_id,
    tools=[add_item],
    add_session_state_to_context=True,
    instructions="You manage a shopping list. Current list: {shopping_list}",
)


# ✅ FIRST RUN → initialize state
agent.print_response(
    "add milk to shopping list",
    session_state={"shopping_list": []}
)
print(agent.get_session_state())


# ✅ SECOND RUN → DO NOT pass session_state again
agent.print_response("add eggs to shopping list")
print(agent.get_session_state())