    from agno.agent import Agent
    from agno.models.anthropic import Claude
    from dotenv import load_dotenv
    from agno.db.sqlite import SqliteDb


    #load env
    load_dotenv()

    #build a database
    db=SqliteDb(db_file="session_state_db/temp.db")

    #give session and user id
    session_id="1"
    user_id="user_A"

    #model
    llm = Claude(id="claude-sonnet-4-6")

    #create a session state
    user_info={"name":"swarna","age":21}

    #agent
    agent = Agent(
        name="my_agent",
        model=llm,
        db=db,
        session_id="1",
        session_state=user_info,
        add_session_state_to_context=True,
        user_id=user_id,
        instructions="User's name is {name}. Answer using this.",
    )

agent.print_response(input="can you tell my name?",session_state={"name":"swarna","age":21})

print(agent.get_session_state(session_id))
