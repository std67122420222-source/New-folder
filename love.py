from flask import Flask, render_template, request
import random
print("START APP")

app = Flask(__name__)


class Love:
    def __init__(self, partner_name):
        self.name = partner_name
        self.messages = [
            f"รัก{self.name}มากๆ ❤️",
            f"{self.name}คือกำลังใจของเค้านะ 💕",
            f"วันนี้{self.name}เหนื่อยไหมคับ 🥰",
            f"ดีใจที่มี{self.name}อยู่ในชีวิตนะ 🌹",
            f"อยู่กับพี่ไปนานๆนะ{self.name}💓"
        ]

    def generate(self, count):
        result = []

        if count > 1000:
            result.append("⚠️ ระวังมดจะขึ้น CPU 🐜💻")
        elif count > 500:
            result.append("🐜 มดขึ้นจอแล้วววว")
        elif count > 100:
            result.append("💖 คลั่งรักเกินนนนน")

        for i in range(1, count + 1):
            result.append(f"🌟 ครั้งที่ {i}: {random.choice(self.messages)}")

        result.append(f"✨ รัก{self.name}ที่สุดในโลกกกกก 🎉")
        return result


@app.route("/", methods=["GET", "POST"])
def index():
    messages = []

    if request.method == "POST":
        name = request.form["name"]
        count = int(request.form["count"])
        bot = Love(name)
        messages = bot.generate(count)

    return render_template("index.html", messages=messages)


if __name__ == "__main__":
    app.run(debug=True)
