from dotenv import load_dotenv

from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser

load_dotenv()

# Initialize OpenAI model
model = ChatOpenAI(model="gpt-4o-mini", temperature=0)

# Initialize JSON Output Parser
parser = JsonOutputParser()

# Create prompt template
template = PromptTemplate(
    template="""
    Give me information about {topic}.

    Return the response in JSON format with the following fields:
    - name
    - scientific_name
    - description
    - interesting_facts
    - applications

    {format_instructions}
    """,
    input_variables=["topic"],
    partial_variables={"format_instructions": parser.get_format_instructions()},
)

# Create chain
chain = template | model | parser

# Invoke chain
result = chain.invoke({"topic": "Artificial Intelligence"})

# Print result
print("\n--- JSON Output ---")
print(result)

print("\n--- Individual Fields ---")
print("Name:", result["name"])
print("Scientific Name:", result["scientific_name"])
print("Description:", result["description"])
print("Interesting Facts:", result["interesting_facts"])
print("Applications:", result["applications"])

print("\nResult Type:", type(result))
