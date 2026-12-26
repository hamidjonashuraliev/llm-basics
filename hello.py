import os
from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()
client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

response = client.messages.create(
    model="claude-haiku-5-5",
    max_tokens=500,
    temperature=0,
    system="Sen o'zbek tilida qisqa va aniq javob beradigan yordamchisan.",
    messages=[
        {"role": "user", "content": "Koreyada talaba vizasi bilan ishlash mumkinmi?"}
    ],
)

print(response.content[0].text)
print("Tokenlar:", response.usage.input_tokens, "+", response.usage.output_tokens)
