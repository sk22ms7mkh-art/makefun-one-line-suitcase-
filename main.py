import os

ENTRY = "I unpacked my suitcase and found the sea still folded inside my shirt, smelling of salt and the last morning I did not want to leave."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
