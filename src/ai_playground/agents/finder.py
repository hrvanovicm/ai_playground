from ddgs.exceptions import DDGSException
from langchain.agents import create_agent
from langchain.messages import HumanMessage
from langchain.tools import tool
from langchain_deepseek import ChatDeepSeek
from langfuse import observe
from langfuse.langchain import CallbackHandler

from ai_playground.observability import get_langfuse, get_search_wrapper


@observe(name="finder-run")
def run() -> None:
    langfuse = get_langfuse()
    langfuse_handler = CallbackHandler()

    llm = ChatDeepSeek(temperature=0, model="deepseek-flash")
    agent = create_agent(
        tools=[search_linkedin],
        model=llm,
        system_prompt="Try only once with the provided name, and return only the user's name, LinkedIn URL, and a description of that URL.",
    )
    response = agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": 'Find the LinkedIn profile of the user "Mirza Hrvanović"',
                }
            ]
        },
        config={"callbacks": [langfuse_handler]},
    )

    print(response["messages"][-1].content)
    langfuse.flush()


@tool
def search_linkedin(userName: str) -> str:
    """Search the internet for a user's LinkedIn profile.

    Args:
        userName: The user's full name and nothing else.

    Returns:
        The search result.
    """
    search_wrapper = get_search_wrapper()

    try:
        return search_wrapper.invoke(f"{userName} LinkedIn.")
    except DDGSException:
        return "No results found."
