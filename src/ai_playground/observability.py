from functools import cache

from dotenv import load_dotenv
from langfuse import Langfuse, get_client

load_dotenv()

@cache
def get_langfuse() -> Langfuse:
    client = get_client()
    assert client.auth_check()
    return client
