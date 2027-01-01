from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

# Initialize OpenAI model
model = ChatOpenAI(model="gpt-4o-mini", temperature=0.7)

# Create prompt template
prompt = PromptTemplate(template="Explain {topic} in simple words with an example.", input_variables=["topic"])

# Initialize output parser
parser = StrOutputParser()

# Create simple chain
chain = prompt | model | parser

# Execute chain
result = chain.invoke({"topic": "Artificial Intelligence"})

print(result)

chain.get_graph().print_ascii()
