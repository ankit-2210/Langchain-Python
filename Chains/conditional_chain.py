from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableBranch

load_dotenv()

# 1. Initialize LLM
model = ChatOpenAI(model="gpt-4o-mini", temperature=0.7)

parser = StrOutputParser()

# 2. Sentiment Analysis Prompt
sentiment_prompt = PromptTemplate(
    template="""
    Analyse the sentiment of the following text.

    Text: {text}

    Classify it into exactly one category:
    Positive, Negative, or Neutral.

    Return only the category name.
    """,
    input_variables=["text"],
)

sentiment_chain = sentiment_prompt | model | parser

# 3. Positive Response Prompt
positive_prompt = PromptTemplate(
    template="""
    The user has shared positive feedback:

    {text}

    Generate a friendly, appreciative and encouraging response.
    """,
    input_variables=["text"],
)

# 4. Negative Response Prompt
negative_prompt = PromptTemplate(
    template="""
    The user has shared negative feedback:

    {text}

    Generate an empathetic and supportive response.
    Acknowledge the problem and offer help.
    """,
    input_variables=["text"],
)

# 5. Neutral Response Prompt
neutral_prompt = PromptTemplate(
    template="""
    The user has shared neutral feedback:

    {text}

    Generate a polite and informative response.
    """,
    input_variables=["text"],
)

# 6. Create Response Chains
positive_chain = positive_prompt | model | parser
negative_chain = negative_prompt | model | parser
neutral_chain = neutral_prompt | model | parser

# 7. Conditional Chain
conditional_chain = RunnableBranch(
    (lambda x: x["sentiment"].strip().lower() == "positive", positive_chain),
    (lambda x: x["sentiment"].strip().lower() == "negative", negative_chain),
    neutral_chain,
)

# 8. Take User Input
user_text = input("Enter your feedback: ")

# 9. Analyse Sentiment
sentiment = sentiment_chain.invoke({"text": user_text})

print("\nDetected Sentiment:", sentiment)

# 10. Generate Response According to Sentiment
result = conditional_chain.invoke({"text": user_text, "sentiment": sentiment})

# 11. Display Final Output
print("\n========== FINAL RESPONSE ==========")
print(result)


#            User Input
#              |
#              v
#       Sentiment Prompt
#              |
#              v
#             LLM
#              |
#              v
#      Sentiment Analysis
#              |
#              v
#       RunnableBranch
#              |
#    +---------+---------+
#    |         |         |
# Positive  Negative  Neutral
#    |         |         |
#    v         v         v
# Positive  Negative  Neutral
# Response  Response  Response
#    |         |         |
#    +---------+---------+
#              |
#              v
#         Final Output
