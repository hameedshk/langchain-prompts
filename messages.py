from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

messages = [
    SystemMessage(content= "You are an expert Langchain programmer"),
    HumanMessage(content= "What is Langchain in simple sentence")
]

model = ChatOpenAI()

result = model.invoke(messages)

messages.append(AIMessage(content=result.content))


print(messages)