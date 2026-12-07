
from backend.services.search import search_documents

question = "How many employees does the company have?"

results = search_documents(question)

print("\nUser Question:", question)
print("\nRelevant PDF Information:")

for i, result in enumerate(results, start=1):
    print(f"\nResult {i}:")
    print(result)
