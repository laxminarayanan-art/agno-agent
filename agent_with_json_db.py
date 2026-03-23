from agno.agent import Agent
from agno.models.anthropic import Claude
from dotenv import load_dotenv
from agno.db.json import JsonDb

load_dotenv()

# Claude Sonnet 4.6
llm = Claude(id="claude-sonnet-4-6")


#add session_id
session_id="session_1"

#create database
db=JsonDb(db_path="chat_history_db",session_table="session_history")

agent = Agent(
    name="my_agent_with_memory",
    model=llm,
    db=db,
    session_id=session_id,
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

messages=agent.get_chat_history(session_id)

for message in messages:
    role,content=message.role,message.content
    print(f"role:{role},content:{content}")

