from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

from dotenv import load_dotenv

load_dotenv()

chat_template = ChatPromptTemplate([
    ('system','You are an expert in {domain}'),
    ('human','what is {topic}')])

model = ChatOpenAI()

prompt = chat_template.invoke({ 'domain':'IAM', 'topic':'RBAC' } )
print (prompt)
result = model.invoke(prompt)
print(result.content)