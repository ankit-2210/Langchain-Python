from langchain_core.runnables import RunnableLambda

def uppercase(text):
    return text.upper()

def add_message(text):
    return f"Welcome to Langchain: {text}"

chain = (
    RunnableLambda(uppercase)
    | RunnableLambda(add_message)
)

result = chain.invoke("python")

print(result)

# {
#   'upper': 'HELLO LANGCHAIN',
#    'lower': 'hello langchain'
# }