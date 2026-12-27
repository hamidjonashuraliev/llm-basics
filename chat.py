import os
from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()
client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

SYSTEM = (
    "Sen Koreyadagi o'zbek talabalarga yordam beradigan do'stona maslahatchisan. "
    "Faqat o'zbek tilida, qisqa (2-4 gap) javob ber. "
    "Bilmagan narsangni o'ylab topma, ochiq ayt."
)

tarix = []  # butun suhbat shu yerda saqlanadi

print("Chatbot tayyor! Chiqish: /exit, tarixni tozalash: /reset\n")

while True:
    savol = input("Siz: ").strip()

    if savol == "":
        continue
    if savol == "/exit":
        print("Xayr!")
        break
    if savol == "/reset":
        tarix = []
        print("[Tarix tozalandi. Bot sizni unutdi.]\n")
        continue

    # 1. Savolni tarixga qo'shamiz
    tarix.append({"role": "user", "content": savol})

    # 2. Butun tarixni yuboramiz
    javob = client.messages.create(
        model="claude-haiku-5-5",
        max_tokens=2000,
        system=SYSTEM,
        output_config={"effort": "low"},
        messages=tarix,
    )

    # 3. Javobni chiqaramiz
    matn = "".join(b.text for b in javob.content if b.type == "text")
    print(f"Bot: {matn}")
    print(
        f"[xabarlar: {len(tarix) + 1}, kirish tokenlari: {javob.usage.input_tokens}]\n"
    )

    # 4. Javobni tarixga qo'shamiz (to'liq holicha)
    tarix.append({"role": "assistant", "content": javob.content})
