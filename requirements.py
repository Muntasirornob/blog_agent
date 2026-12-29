"""Dependency list for the blog agent. Keep in sync with pyproject.toml."""

RUNTIME_REQUIREMENTS = [
    "langgraph>=0.2",
    "langchain-core>=0.3",
    "langchain-openai>=0.2",
    "tavily-python>=0.5",
    "pydantic>=2",
    "python-dotenv>=1",
]

DEV_REQUIREMENTS = [
    "pytest>=8",
]

REQUIREMENTS = RUNTIME_REQUIREMENTS + DEV_REQUIREMENTS


if __name__ == "__main__":
    for requirement in REQUIREMENTS:
        print(requirement)
