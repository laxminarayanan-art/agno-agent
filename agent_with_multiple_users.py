from agno.agent import Agent
from agno.models.anthropic import Claude
from agno.db.sqlite import SqliteDb
from dotenv import load_dotenv

load_dotenv()

# Claude Sonnet 4.6
llm = Claude(id="claude-sonnet-4-6")


#add user id
user_id="user_1"
#create database
db=SqliteDb(db_file="chat_history_db/sqliyeexp.db")

agent = Agent(
    name="my_agent_with_memory",
    model=llm,
    db=db,
    add_history_to_context=True,
    num_history_runs=5,
    markdown=True,
    stream=True
)

#session creation
session_transformer="session_transformer"
session_rag="session_rag"

#session_id="session_transformer"
agent.print_response("hi, can you explain about transformers to me in 100 words?",session_id=session_transformer)

#session_id="session_rag"
agent.print_response("hi, can you explain me about rag in 100 words?",session_id=session_rag)

agent.print_response("what is this conversation about?",session_id=session_transformer)

agent.print_response("what is this conversation about?",session_id=session_rag)

print("\n \n transforms history")

messages=agent.get_chat_history(session_transformer)

for message in messages:
    role,content=message.role,message.content
    print(f"role:{role},content:{content}")

print("\n \n rag history")

messages=agent.get_chat_history(session_rag)

for message in messages:
    role,content=message.role,message.content
    print(f"role:{role},content:{content}")

