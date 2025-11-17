from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from tavily import TavilyClient
from langchain_tavily import TavilySearch
load_dotenv()


# @tool
# def search(query:str)->str:
#     #under the hood this description is used by LLM to decide whether to call this tool or not.
#     """
#     Tool that searches over internet
#     Args:
#         query (str): the query to search for
#     Returns:
#         the search result
#     """
#     print(f"Searching for {query}...")
#     return tavily.search(query=query)

llm = ChatOpenAI(temperature=0 , model = "gpt-5")
tools = [TavilySearch()]
agent = create_agent(model=llm, tools=tools)


def main():
    print("Hello from langchain-course!")
    result = agent.invoke({"messages" : HumanMessage(content="Should I sell my expedia shares and buy gold in india today?")})
    #llm decides which tool to call based on the user input and langchain calls that tool.
    print(f"Agent response: {result}")
    

if __name__ == "__main__":
    main()
