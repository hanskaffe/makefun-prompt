import os

PROMPT = "A [subject], [place], [light], golden rim light, 85mm lens, ultra detailed, no text"
DETAIL = "Detail: golden rim light."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(PROMPT + "\n" + DETAIL + "\n")
