import sys

def konten_laden():
    konten = []
    datei = open("Konten.txt", "r")
    for zeile in datei:
        if zeile.strip() == "":      
            continue                
        teile = zeile.strip().split(";")
        konto = {
            "nummer": teile[0],
            "name": teile[1],
            "pin": teile[2],
            "kontostand": float(teile[3])
        }
        konten.append(konto)
    datei.close()
    return konten
def konten_speichern(konten):
    datei = open("Konten.txt", "w")
    for konto in konten:
        zeile = konto["nummer"] + ";" + konto["name"] + ";" + konto["pin"] + ";" + str(konto["kontostand"])
        datei.write(zeile + "\n")
    datei.close()
def konto_finden(konten, nummer):
    for konto in konten:
        if konto["nummer"] == nummer:
            return konto
    return None
def startmenu():
    eingabe = input("""Willkommen zu Kosondi
Was möchten Sie machen?
1. Kontostand   2. Einzahlen  3. Auszahlen  4. Überweisen  5. Beenden  6. Verlauf
""")
    return eingabe
def programmEnde():
    if namensfehler == 1:
        print("Ich wünsche Ihnen, einen schönen Tag!")
    else:
        print("Noch einen schönen Tag,", konto["name"])
    sys.exit()
def beendmenu():
    while True:
        wahl = input("""Was möchten Sie machen
1. Hauptmenü  2. Beenden
""")
        if wahl == "1":
            return
        elif wahl == "2":
            konten_speichern(konten)
            programmEnde()
        else:
            print("Bitte 1 oder 2 wählen.")

max_versuche = 3
Auszahlungslimit = 1000.0
überweisungslimit = 5000.0
einzahlungslimit = 5000.0
versuche = 0
namensfehler = 0
angemeldet = False
konten = konten_laden()
verlauf = []

while True:
    while True:
        nummer = input("Bitte Kontonummer eingeben: ")
        konto = konto_finden(konten, nummer)
        if konto is None:
            print("Dieses Konto gibt es nicht. Bitte nochmals versuchen.")
        else:
            break

    while versuche < max_versuche:
        anmeldungPIN = input("Bitte PIN eingeben: ")
        try:
            int(anmeldungPIN)
        except ValueError:
            print("Bitte nur Zahlen eingeben.")
            versuche += 1
            continue

        if anmeldungPIN == konto["pin"]:
            print("Anmeldung erfolgreich! Willkommen,", konto["name"])
            angemeldet = True
            break
        else:
            versuche += 1
            if versuche < max_versuche:
                print("Falscher PIN, verbleibende Versuche:", max_versuche - versuche)

    if angemeldet:
        break
    else:
        namensfehler = 1
        print("Maximale Versuche erreicht! Anmeldung abgebrochen.")
        programmEnde()

while True:
    eingabe = startmenu()

    if eingabe == "5":
        print("Sie haben die Anwendung beendet")
        konten_speichern(konten)
        programmEnde()

    elif eingabe == "4":
        while True:
            zielnummer = input("Bitte Kontonummer vom Empfänger eingeben: ")
            empfänger = konto_finden(konten, zielnummer)
            if empfänger is None:
                print("Dieses Konto gibt es nicht. Bitte nochmals versuchen.")
                continue
            if zielnummer == konto["nummer"]:
                print("Sie können nicht an sich selbst überweisen.")
                continue
            break

        while True:
            try:
                überweisangabe = float(input("Wie viel möchten Sie überweisen? "))
                if überweisangabe <= 0:
                    print("Bitte gültige Zahl eingeben")
                    continue
                if überweisangabe > überweisungslimit:
                    print("Sie überschreiten die Überweisungslimite von", überweisungslimit, "CHF")
                    continue
                if überweisangabe > konto["kontostand"]:
                    print("Sie haben nicht so viel auf Ihrem Konto, Sie haben:", konto["kontostand"], "CHF")
                    continue
                konto["kontostand"] -= überweisangabe
                empfänger["kontostand"] += überweisangabe
                verlauf.append(f"Überweisung an {empfänger['name']}: -{überweisangabe} CHF")
                print(f"Sie haben {überweisangabe} CHF an", empfänger["name"], "überwiesen.")
                print("Ihr neuer Kontostand beträgt:", konto["kontostand"], "CHF")
                break
            except ValueError:
                print("Bitte gültige Zahl eingeben")

        beendmenu()

    elif eingabe == "3":
        while True:
            try:
                auszahlangabe = float(input("Wie viel möchten Sie auszahlen? "))
                if auszahlangabe <= 0:
                    print("Bitte gültige Zahl eingeben")
                    continue
                if auszahlangabe > Auszahlungslimit:
                    print("Sie überschreiten die Auszahlungslimite von", Auszahlungslimit, "CHF")
                    continue
                if auszahlangabe > konto["kontostand"]:
                    print("Sie haben nicht so viel auf Ihrem Konto, Sie haben:", konto["kontostand"], "CHF")
                    continue
                konto["kontostand"] -= auszahlangabe
                verlauf.append(f"Auszahlung: -{auszahlangabe} CHF")
                print(f"Sie haben nun {auszahlangabe} CHF ausgezahlt, Ihr Guthaben beträgt:", konto["kontostand"], "CHF")
                break
            except ValueError:
                print("Bitte gültige Zahl eingeben")

        beendmenu()

    elif eingabe == "2":
        while True:
            try:
                einzahlangabe = float(input("""Wie viel möchten Sie einzahlen? ACHTUNG: Limite beträgt 5000 CHF
"""))
                if einzahlangabe <= 0:
                    print("Bitte gültige Zahl eingeben")
                    continue
                if einzahlangabe > einzahlungslimit:
                    print("Sie überschreiten die Einzahlungslimite von", einzahlungslimit, "CHF")
                    continue
                konto["kontostand"] += einzahlangabe
                verlauf.append(f"Einzahlung: +{einzahlangabe} CHF")
                print(f"Sie haben nun {einzahlangabe} CHF eingezahlt, Ihr Guthaben beträgt:", konto["kontostand"], "CHF")
                break
            except ValueError:
                print("Bitte gültige Zahl eingeben")

        beendmenu()

    elif eingabe == "1":
        print("Ihr Kontostand beträgt:", konto["kontostand"], "CHF")
        beendmenu()

    elif eingabe == "6":
        if len(verlauf) == 0:
            print("Noch keine Buchungen.")
        else:
            print("Ihr Verlauf:")
            for eintrag in verlauf:
                print(eintrag)
        beendmenu()

    else:
        print("Bitte eine Zahl von 1 bis 6 wählen.")

    konten_speichern(konten)
