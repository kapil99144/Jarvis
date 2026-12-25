import os, datetime, webbrowser, urllib.parse

def bolo(text):
    print("Jarvis:", text)
    os.system(f'termux-tts-speak "{text}"')

def suno():
    # Abhi type karke test karenge, voice next step me jodenge
    return input("Tum bolo: ").lower()

bolo("Hello Kapil, main Jarvis hu. Bolo kya karna hai?")

while True:
    cmd = suno()

    if "date" in cmd or "tareekh" in cmd:
        aaj = datetime.datetime.now().strftime("%d %B %Y, %A")
        bolo(f"Aaj {aaj} hai")

    elif "time" in cmd:
        bolo(datetime.datetime.now().strftime("Abhi %I:%M %p baje hain"))

    elif "youtube" in cmd:
        gaana = cmd.replace("youtube", "").replace("kholo", "").replace("chalao", "").strip()
        url = "https://www.youtube.com/results?search_query=" + urllib.parse.quote(gaana)
        os.system(f'termux-open-url "{url}"')
        bolo(f"YouTube pe {gaana} khol raha hu")

    elif "wife" in cmd and "call" in cmd:
        bolo("Wife ko call laga raha hu")
        # Yahan wife ka number dalega, abhi khali rakho
        # os.system("termux-telephony-call NUMBER")

    elif "band" in cmd or "bye" in cmd:
        bolo("Theek hai, band ho raha hu")
        break

    else:
        bolo("Ye wala kaam abhi seekha nahi hai, next update me sikhunga")
