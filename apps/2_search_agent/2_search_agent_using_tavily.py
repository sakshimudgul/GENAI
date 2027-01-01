from dotenv import load_dotenv
load_dotenv()

from langchain_tavily import TavilySearch
from langchain_groq import ChatGroq
from langchain.agents import create_agent

llm = ChatGroq(model ="openai/gpt-oss-120b")
search = TavilySearch()

agent = create_agent(
    model=llm,
    tools=[search],
    system_prompt="""You are a agent and can search for any question"""
)


while True:
    query = input("user: ")
    if query.lower() == "exit":
        print("Good Bye")
        break
    response = agent.invoke({"messages": [{"role": "user", "content": query}]})
    print("AI: ", response["messages"][-1].content)