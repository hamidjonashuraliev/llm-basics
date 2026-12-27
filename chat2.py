import os
import anthropic
from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()
client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

MODEL = "claude-haiku-5-5"
SYSTEM = (
    "Sen Koreyadagi o'zbek talabalarga yordam beradigan do'stona maslahatchisan. "
    "Faqat o'zbek tilida javob ber. Bilmagan narsangni o'ylab topma."
)

tarix = []
print("Chatbot v2 (streaming). Chiqish: /exit, tozalash: /reset\n")

while True:
    savol = input("Siz: ").strip()
    if savol == "":
        continue
    if savol == "/exit":
        print("Xayr!")
        break
    if savol == "/reset":
        tarix = []
        print("[Tarix tozalandi]\n")
        continue

    tarix.append({"role": "user", "content": savol})

    try:
        print("Bot: ", end="", flush=True)
        with client.messages.stream(
            model=MODEL,
            max_tokens=2000,
            system=SYSTEM,
            output_config={"effort": "low"},
            messages=tarix,
        ) as stream:
            for bolak in stream.text_stream:
                print(bolak, end="", flush=True)  # so'zma-so'z chiqarish
            javob = stream.get_final_message()

        print(
            f"\n[tokenlar: {javob.usage.input_tokens} kirish, {javob.usage.output_tokens} chiqish]\n"
        )
        tarix.append({"role": "assistant", "content": javob.content})

    except anthropic.AuthenticationError:
        print("\n[Xato] API kaliti noto'g'ri. .env faylni tekshiring.\n")
        tarix.pop()  # javobsiz qolgan savolni tarixdan olib tashlaymiz
    except anthropic.NotFoundError:
        print(f"\n[Xato] '{MODEL}' modeli topilmadi. Nomini tekshiring.\n")
        tarix.pop()
    except anthropic.RateLimitError:
        print("\n[Xato] So'rovlar ko'payib ketdi yoki kredit tugadi. Biroz kuting.\n")
        tarix.pop()
    except anthropic.APIConnectionError:
        print("\n[Xato] Internetga ulanib bo'lmadi. Ulanishni tekshiring.\n")
        tarix.pop()
    except anthropic.APIConnectionError as e:
        print("\n[Xato] Internetga ulanib bo'lmadi. Ulanishni tekshiring.")
        print(f"[Tafsilot] {repr(e.__cause__)}\n")
        tarix.pop()
