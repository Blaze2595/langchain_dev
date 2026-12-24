from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage
from tools import calculator

load_dotenv()

agent = create_agent(model='gpt-4.1-mini',system_prompt="Answer to any queries within 10 words",tools=[calculator])

response = agent.invoke(
    {"messages":[HumanMessage("What is 10 modulo 3")]}
)

print(response['messages'][-1].content)