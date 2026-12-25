from langchain_core.prompts import PromptTemplate
from langchain_deepseek import ChatDeepSeek
from langfuse import observe
from langfuse.langchain import CallbackHandler

from ai_playground.observability import get_langfuse


@observe(name="introduce-run")
def run() -> None:
    langfuse = get_langfuse()
    langfuse_handler = CallbackHandler()

    introduction = """
    Hi everyone, I'm Mirza. I started my career at 20, and I'm 25 at the time of writing this.
    I've always focused on back-end development, mostly because I'm not a fan of keeping up with constantly changing Android and web SDKs and guidelines, especially JS frameworks.
    Even though Spring suffers from the same issue of evolving too rapidly, I enjoy having the flexibility to switch languages and frameworks whenever things start to get stale.
    Right now, my main focus is integrating AI into existing software and building efficient AI workflows. This is one of my exercises toward that goal.
    """
    template = f'From this text: " {introduction} "Extract the user name, years of experience and recommended role.'

    prompt = PromptTemplate(input_variables=["introduction"], template=template)
    llm = ChatDeepSeek(temperature=0, model="deepseek-flash")
    chain = prompt | llm
    response = chain.invoke(
        input={"introduction": introduction}, config={"callbacks": [langfuse_handler]}
    )
    print(response.content)
    langfuse.flush()
