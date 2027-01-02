from langchain_core.runnables import RunnableLambda

def primary_function(x):
    raise ValueError("Primary operation failed")

def fallback_function(x):
    return "Fallback executed successfully"

primary = RunnableLambda(primary_function)
fallback = RunnableLambda(fallback_function)

chain = primary.with_fallbacks([fallback])

result = chain.invoke("Hello")

print(result)   # Fallback executed successfully
