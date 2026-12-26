import os
import time
from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()
client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))


def sora(savol, system="Sen yordamchisan.", effort="low"):
    javob = client.messages.create(
        model="claude-haiku-5-5",
        max_tokens=2000,
        system=system,
        output_config={"effort": effort},
        messages=[{"role": "user", "content": savol}],
    )
    matn = "".join(b.text for b in javob.content if b.type == "text")
    return matn, javob.usage.input_tokens, javob.usage.output_tokens


# 1-TAJRIBA: bir xil savol, 3 marta
savol = "Mening kafem uchun bitta nom o'ylab top. Faqat nomni yoz."
print("=== 1-TAJRIBA: bir xil savol 3 marta ===")
for i in range(3):
    print(i + 1, sora(savol)[0])

# 2-TAJRIBA: system prompt
savol = "Internet nima? 2 gapda tushuntir."
print("\n=== 2-TAJRIBA: system prompt ===")
print("Oddiy:", sora(savol)[0])
print(
    "\nBolaga:",
    sora(savol, system="Sen 5 yoshli bolaga tushuntiradigan o'qituvchisan.")[0],
)

# 3-TAJRIBA: tokenlar
print("\n=== 3-TAJRIBA: tokenlar ===")
uz = "Koreyada talaba vizasi bilan qanday ishlash mumkin?"
en = "How can I work in Korea with a student visa?"
print("O'zbekcha kirish tokenlari:", sora(uz)[1])
print("Inglizcha kirish tokenlari:", sora(en)[1])

# 4-TAJRIBA: effort
savol = "Bir guruhda 23 kishi bor. Ikkitasining tug'ilgan kuni bir kunga to'g'ri kelish ehtimoli taxminan qancha? Qisqa javob ber."
print("\n=== 4-TAJRIBA: effort ===")
for e in ["low", "high"]:
    t = time.time()
    matn, _, chiqish = sora(savol, effort=e)
    print(f"{e}: {time.time() - t:.1f} soniya, {chiqish} chiqish tokeni")
    print(matn, "\n")
