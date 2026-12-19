from langchain_openai import ChatOpenAI


def build_llm(model: str) -> ChatOpenAI:
    return ChatOpenAI(model=model)
