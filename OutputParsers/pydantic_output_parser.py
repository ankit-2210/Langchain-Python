from dotenv import load_dotenv
from typing import List

from pydantic import BaseModel, Field
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser

load_dotenv()


# 1. Define Pydantic Model
class Technology(BaseModel):
    name: str = Field(description="Name of the technology")
    description: str = Field(description="Detailed description of the technology")
    advantages: List[str] = Field(description="List of advantages")
    disadvantages: List[str] = Field(description="List of disadvantages")
    applications: List[str] = Field(description="Real-world applications")


# 2. Initialize OpenAI Model
model = ChatOpenAI(model="gpt-4o-mini", temperature=0)

# 3. Initialize Pydantic Output Parser
parser = PydanticOutputParser(pydantic_object=Technology)

# 4. Get Formatting Instructions
format_instructions = parser.get_format_instructions()

# 5. Create Prompt Template
template = PromptTemplate(
    template="""
    Explain the following technology: {topic}

    Provide the response according to the required Pydantic schema.

    {format_instructions}
    """,
    input_variables=["topic"],
    partial_variables={"format_instructions": format_instructions},
)

# 6. Create LangChain Pipeline
chain = template | model | parser

# 7. Execute Chain
result = chain.invoke({"topic": "Artificial Intelligence"})

# 8. Display Output
print("\n--- Pydantic Output ---")
print(result)

print("\n--- Individual Fields ---")
print("Name:", result.name)
print("Description:", result.description)
print("Advantages:", result.advantages)
print("Disadvantages:", result.disadvantages)
print("Applications:", result.applications)

print("\n--- Result Type ---")
print(type(result))

# 9. Convert Pydantic Object to Dictionary
print("\n--- Dictionary Output ---")
print(result.model_dump())

# 10. Convert Pydantic Object to JSON
print("\n--- JSON Output ---")
print(result.model_dump_json(indent=4))
