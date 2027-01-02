from langchain_core.runnables import RunnableLambda

def text_uppercase(text):
    return text.upper();

uppercase_chain = RunnableLambda(text_uppercase)

result = uppercase_chain.invoke("hello langchain")

print(result)
