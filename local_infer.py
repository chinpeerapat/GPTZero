"""
Interactive local inference. Uses CPU automatically when CUDA is unavailable.
"""

from model import GPT2PPL

model = GPT2PPL()

print("Please enter your sentence: (Press Enter twice to start processing)")
contents = []
while True:
    line = input()
    if len(line) == 0:
        break
    contents.append(line)
sentence = "\n".join(contents)

print(model(sentence))
