
from src.llm import generate_answer

question = "What is AWS Glue?"

context = """
AWS Glue is a serverless data integration service.
It helps users discover, prepare, move, and integrate
data from multiple sources.

It can be used for analytics, machine learning,
and application development.
"""

answer = generate_answer(question, context)

print("\nGenerated Answer:\n")
print(answer)
