from functools import cache

from dotenv import load_dotenv
from langchain_community.tools import DuckDuckGoSearchResults
from langchain_community.utilities import DuckDuckGoSearchAPIWrapper
from langfuse import Langfuse, get_client

load_dotenv()

@cache
def get_langfuse() -> Langfuse:
    client = get_client()
    assert client.auth_check()
    return client


def get_search_wrapper():
    wrapper = DuckDuckGoSearchAPIWrapper(region="wt-wt", max_results=20)
    search = DuckDuckGoSearchResults(api_wrapper=wrapper)
    return search
