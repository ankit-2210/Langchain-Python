from dotenv import load_dotenv

from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_classic.output_parsers import StructuredOutputParser, ResponseSchema

load_dotenv()

# Initialize OpenAI model
model = ChatOpenAI(model="gpt-4o-mini", temperature=0)

# Define response schema
schema = [
    ResponseSchema(name="name", description="Name of the technology"),
    ResponseSchema(name="description", description="Description of the technology"),
    ResponseSchema(name="advantages", description="List of advantages"),
    ResponseSchema(name="disadvantages", description="List of disadvantages"),
    ResponseSchema(name="applications", description="List of real-world applications"),
]

# Initialize Structured Output Parser
parser = StructuredOutputParser.from_response_schemas(response_schemas=schema)

# Get formatting instructions
format_instructions = parser.get_format_instructions()

# Create prompt template
template = PromptTemplate(
    template="""
    Explain the following technology: {topic}

    Provide the response according to the required schema.

    {format_instructions}
    """,
    input_variables=["topic"],
    partial_variables={"format_instructions": format_instructions},
)

# Create LangChain pipeline
chain = template | model | parser

# Execute chain
result = chain.invoke({"topic": "Artificial Intelligence"})

# Display output
print("\n--- Structured Output ---")
print(result)

print("\n--- Individual Fields ---")
print("Name:", result["name"])
print("Description:", result["description"])
print("Advantages:", result["advantages"])
print("Disadvantages:", result["disadvantages"])
print("Applications:", result["applications"])

print("\nResult Type:", type(result))
