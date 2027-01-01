from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

# Initialize OpenAI model
model = ChatOpenAI(model="gpt-4o-mini", temperature=0.7)

parser = StrOutputParser()

# First prompt: Generate report
report_prompt = PromptTemplate(template="Write a detailed report on the following topic: {topic}", input_variables=["topic"])

# Second prompt: Generate summary
summary_prompt = PromptTemplate(
    template="""
    Summarize the following report in 5 points:

    {report}
    """,
    input_variables=["report"],
)

# First chain: Topic -> Report
report_chain = report_prompt | model | parser

# Second chain: Report -> Summary
summary_chain = summary_prompt | model | parser

# Sequential execution
report = report_chain.invoke({"topic": "Artificial Intelligence"})

summary = summary_chain.invoke({"report": report})

# Display results
print("\n========== GENERATED REPORT ==========\n")
print(report)

print("\n========== FINAL SUMMARY ==========\n")
print(summary)
