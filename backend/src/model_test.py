from transformers import pipeline

print("Loading AI model... please wait")

ai = pipeline("text-generation", model="gpt2")

result = ai("Health tip for fever:", max_length=50)

print(result[0]["generated_text"])