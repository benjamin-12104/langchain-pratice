from langchain_ollama import ChatOllama

llm = ChatOllama(
    model="lfm3:latest",
    base_url="http://localhost:11434",  # default, can omit
)

def local_llm(prompt):
    return llm.invoke(prompt)

