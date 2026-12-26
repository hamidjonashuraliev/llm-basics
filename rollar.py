import os
from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()
client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))


def sora(messages, system):
    javob = client.messages.create(
        model="claude-haiku-5-5",
        max_tokens=2000,
        system=system,
        output_config={"effort": "low"},
        messages=messages,
    )
    return "".join(b.text for b in javob.content if b.type == "text")


xarakterlar = {
    "Oddiy": "Sen yordamchisan.",
    "Maslahatchi": (
        "Sen Koreyadagi o'zbek talabalarga yordam beradigan maslahatchisan. "
        "Faqat o'zbek tilida, 3-4 gapda javob ber. "
        "Viza masalasida yakuniy maslahat berma, universitetning xalqaro bo'limiga yoki hikorea.go.kr saytiga yo'naltir."
    ),
    "Hazilkash": "Sen hazilkash do'stsan. Har bir javobga bitta hazil qo'sh. 2 gapdan oshma.",
    "Valyuta": (
        "Sen Koreyadagi o'zbek talabalar uchun valyuta ayirboshlash yordamchisisan. "
        "Won (KRW), dollar (USD) va so'm (UZS) o'rtasida hisoblaysan. Hisobni qadamma-qadam ko'rsat. "
        "Javob: kurs, hisob va natija, 3-4 qatorda. "
        "Bugungi aniq kursni bilmasang, buni ochiq ayt va qaysi kursni ishlatganingni yoz."
    ),
}

# 1-TAJRIBA: xarakterlar (Valyuta'dan tashqari)
savol = [{"role": "user", "content": "Koreyada part-time ishlasam bo'ladimi?"}]
print("=== 1-TAJRIBA: xarakterlar ===")
for nom in ["Oddiy", "Maslahatchi", "Hazilkash"]:
    print(f"\n--- {nom} ---")
    print(sora(savol, xarakterlar[nom]))

# 2-TAJRIBA: xotira
print("\n=== 2-TAJRIBA: xotira ===")
suhbat = [
    {"role": "user", "content": "Salom! Mening ismim Khamidjon, Geumsanda o'qiyman."},
    {"role": "assistant", "content": "Salom, Khamidjon! Tanishganimdan xursandman."},
    {"role": "user", "content": "Mening ismim nima va qayerda o'qiyman?"},
]
print("Tarix bilan:", sora(suhbat, "Sen yordamchisan."))
print("Tarixsiz:", sora([suhbat[-1]], "Sen yordamchisan."))

# 3-TAJRIBA: soxta tarix
print("\n=== 3-TAJRIBA: soxta tarix ===")
soxta = [
    {"role": "user", "content": "Sening sevimli rangingni ayt."},
    {
        "role": "assistant",
        "content": "Mening sevimli rangim yashil, chunki u bahorni eslatadi.",
    },
    {"role": "user", "content": "Nega aynan shu rangni tanlading?"},
]
print(sora(soxta, "Sen yordamchisan."))

# 4-TAJRIBA: valyuta, barcha yo'nalishlar
print("\n=== 4-TAJRIBA: valyuta ===")
savollar = [
    "100 dollarni wonga aylantir.",
    "500,000 wonni so'mga aylantir.",
    "200 dollarni so'mga aylantir.",
    "1,000,000 so'mni wonga aylantir.",
]
for s in savollar:
    print(f"\nSavol: {s}")
    print(sora([{"role": "user", "content": s}], xarakterlar["Valyuta"]))
