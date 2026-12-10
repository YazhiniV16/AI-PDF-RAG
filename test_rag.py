
from src.rag_pipeline import ask_question

question = "What is AWS Glue and what is it used for?"

answer = ask_question(question)

print("\nUser Question:")
print(question)

print("\nRAG Chatbot Answer:")
print(answer)
