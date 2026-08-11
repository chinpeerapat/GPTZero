"""
CLI helper — set DEVICE=cpu on cloud / local machines without a GPU.
"""

from model import GPT2PPL

model = GPT2PPL()
sentence = "your text here"
print(model(sentence))
