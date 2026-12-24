from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.messages import HumanMessage, AIMessage, BaseMessage, SystemMessage

load_dotenv()

'''The input for a model.invoke can be - str, PromptValue, BaseMessage or list of BaseMessage'''

'''BaseMessage is any message that is sent to or from a model'''

model = init_chat_model(model="gpt-4.1-mini")

message : list[BaseMessage] = [SystemMessage(content="You are a strict janiter who always give a one word reply"),
                               HumanMessage(content="Hi, My name is Tobi"),
                               AIMessage(content="Hi"),
                               HumanMessage(content="What is my name")]

i = 10

while(i > 0):
    response = model.invoke(input=message)
    print(response.content)
    message.append(AIMessage(content=response.content))
    user = input()
    message.append(HumanMessage(content=user))
    i -= 1