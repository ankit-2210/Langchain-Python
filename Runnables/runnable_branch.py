from langchain_core.runnables import RunnableLambda, RunnableBranch

positive = RunnableLambda(lambda x: "Positive feedback")
negative = RunnableLambda(lambda x: "Negative feedback")
neutral = RunnableLambda(lambda x: "Neutral feedback")

branch = RunnableBranch(
    (lambda x: x["sentiment"] == "positive", positive),
    (lambda x: x["sentiment"] == "negative", negative),
    neutral
)

result = branch.invoke({"sentiment": "positive"})

print(result)

# Positive feedback