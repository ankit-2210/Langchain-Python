from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel

load_dotenv()

# Initialize OpenAI model
model = ChatOpenAI(model="gpt-4o-mini", temperature=0.7)

parser = StrOutputParser()

# Notes prompt
notes_prompt = PromptTemplate(
    template="""
    Create detailed and easy-to-understand study notes
    from the following text:

    {text}
    """,
    input_variables=["text"],
)

# Quiz prompt
quiz_prompt = PromptTemplate(
    template="""
    Generate 5 multiple-choice questions with answers
    based on the following text:

    {text}
    """,
    input_variables=["text"],
)

# Create individual chains
notes_chain = notes_prompt | model | parser
quiz_chain = quiz_prompt | model | parser

# Execute both chains in parallel
parallel_chain = RunnableParallel(notes=notes_chain, quiz=quiz_chain)

# Input text
text = """
    Artificial Intelligence (AI) is a branch of computer science
    that focuses on creating machines capable of performing tasks
    that typically require human intelligence.

    Machine Learning is a subset of AI that allows systems to
    learn from data without being explicitly programmed.

    Deep Learning is a subset of Machine Learning that uses
    neural networks with multiple layers.
"""

# Invoke parallel chain
result = parallel_chain.invoke({"text": text})

# Display output
print("\n========== STUDY NOTES ==========\n")
print(result["notes"])

print("\n========== QUIZ ==========\n")
print(result["quiz"])

parallel_chain.get_graph().print_ascii()


# - RunnableParallel executes both chains concurrently.
# - Both receive the same input dictionary.
# - notes stores the first chain's output.
# - quiz stores the second chain's output.
# - result is a dictionary containing both results.
