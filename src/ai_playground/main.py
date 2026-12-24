from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_deepseek import ChatDeepSeek
from langfuse import get_client, observe
from langfuse.langchain import CallbackHandler

load_dotenv()

langfuse = get_client()
assert langfuse.auth_check()


@observe()
def main():
    introduction = """
    Hi everyone, I'm Mirza. I started my career at 20, and I'm 25 at the time of writing this.
    I've always focused on back-end development, mostly because I'm not a fan of keeping up with constantly changing Android and web SDKs and guidelines, especially JS frameworks.
    Even though Spring suffers from the same issue of evolving too rapidly, I enjoy having the flexibility to switch languages and frameworks whenever things start to get stale.
    Right now, my main focus is integrating AI into existing software and building efficient AI workflows. This is one of my exercises toward that goal.
    """
    template = f'From this text: " {introduction} "Extract the user name, years of experience and recommended role.'

    langfuse_handler = CallbackHandler()
    prompt = PromptTemplate(input_variables=["introduction"], template=template)
    llm = ChatDeepSeek(temperature=0, model="deepseek-flash")
    chain = prompt | llm
    response = chain.invoke(input={"introduction": introduction}, config={"callbacks": [langfuse_handler]})
    print(response.content)
    langfuse.flush()

if __name__ == "__main__":
    main()
