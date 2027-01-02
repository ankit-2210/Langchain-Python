from langchain_core.runnables import RunnableLambda, RunnableMap

chain = RunnableLambda({
    "uppercase": RunnableLambda(lambda x: x.upper()),
    "length": RunnableLambda(lambda x: len(x))
})

result = chain.invoke("LangChain")

print(result)

# {
#    'uppercase': 'LANGCHAIN',
#    'length': 9
# }
