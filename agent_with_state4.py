from agno.agent import Agent
from agno.models.anthropic import Claude
from dotenv import load_dotenv
from agno.db.sqlite import SqliteDb
from agno.run import RunContext

load_dotenv()

db = SqliteDb(db_file="session_state_db/shopping.db")

user_id = "user_A"

llm = Claude(id="claude-sonnet-4-6")


# ✅ ADD ITEM
def add_item(run_context: RunContext, item: str) -> str:
    item = item.lower()
    state = run_context.session_state

    state.setdefault("shopping_list", [])
    shopping_list = state["shopping_list"]

    if item in shopping_list:
        return f"{item} already exists"

    updated_list = shopping_list + [item]
    state["shopping_list"] = updated_list

    return f"shopping list: {state['shopping_list']}"


# ✅ REMOVE ITEM
def remove_item(run_context: RunContext, item: str) -> str:
    item = item.lower()
    state = run_context.session_state

    state.setdefault("shopping_list", [])
    shopping_list = state["shopping_list"]

    if item not in shopping_list:
        return f"{item} not in list"

    updated_list = [i for i in shopping_list if i != item]
    state["shopping_list"] = updated_list

    return f"{item} removed → {state['shopping_list']}"


# ✅ LIST ITEMS
def list_item(run_context: RunContext) -> str:
    state = run_context.session_state
    state.setdefault("shopping_list", [])

    shopping_list = state["shopping_list"]

    if not shopping_list:
        return "shopping list is empty"

    return "\n".join([f"- {item}" for item in shopping_list])


# ✅ CLEAR LIST
def clear_list(run_context: RunContext) -> str:
    state = run_context.session_state
    state["shopping_list"] = []   # ✅ FIX (must reassign)

    return "shopping list cleared"


# ✅ AGENT
agent = Agent(
    name="my_agent",
    model=llm,
    db=db,
    user_id=user_id,
    tools=[add_item, remove_item, list_item, clear_list],
    add_session_state_to_context=True,
    instructions=(
        "You manage a shopping list. "
        "You can add, remove, list, and clear items. "
        "Current list: {shopping_list}"
    ),
)

#create sessions
fruit_sessions="fruits"
dairy_sessions="dairy"

# ✅ RUNS
agent.print_response(
    "add apple to fruits list",
    session_state={"shopping_list": []},
    session_id=fruit_sessions
)

agent.print_response(
    "add curd to dairy list",
    session_state={"shopping_list": []},
    session_id=dairy_sessions
)

agent.get_session_state(dairy_sessions)
agent.get_session_state(fruit_sessions)

agent.print_response("what is on my list",session_id=fruit_sessions)

agent.print_response("what is in my list",session_id=dairy_sessions)

