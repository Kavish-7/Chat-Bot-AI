from backend.services.embedding import get_embedding

text = "The company has 48 employees."

vector = get_embedding(text)

print("Embedding generated successfully!")

print("Vector dimensions:", len(vector))

print("First 10 values:", vector[:10])