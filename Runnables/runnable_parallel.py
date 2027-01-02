from langchain_core.runnables import RunnableLambda, RunnableParallel

uppercase = RunnableLambda(lambda x: x.upper())
lowercase = RunnableLambda(lambda x: x.lower())

parallel_chain = RunnableParallel(
    upper = uppercase,
    lower = lowercase,
)

result = parallel_chain.invoke("Hello Langchain")

print(result)





