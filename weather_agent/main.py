from .agent import root_agent

if _name_ == "_main_":
    user_input = input("Ask something: ")

    response = root_agent.run(user_input)
    print("Response:", response)