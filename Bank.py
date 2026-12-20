import sys

def konten_laden():
    konten = []
    datei = open("konten.txt", "r")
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
    datei = open("konten.txt", "w")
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
    global eingabe
    eingabe = input("""Willkommen zu Kosondi
Was möchten Sie machen?
1. Kontostand   2. Einzahlen  3. Auszahlen  4. Überweisen  5. Beenden  6. Verlauf
""")
    return eingabe
def programmEnde():
    if namensfehler == 1:
        print("Ich wünsche ihnen, einen schönen Tag!")
    else:
        print("Noch einen schönen Tag,", konto["name"])
    sys.exit()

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
        except:
            print("Bitte nur Zahlen eingeben.")
            versuche += 1
            continue

        if anmeldungPIN == konto["pin"]:
            print("Anmeldung erfolgreich! Willkommen,", konto["name"])
            angemeldet = True
            break
        else:
            versuche += 1
            if versuche == 1:
                print("Falscher PIN noch 2 Versuche")
            if versuche == 2:
                print("Falscher PIN noch 1 Versuch")

    if angemeldet:
        break
    else:
        namensfehler = 1
        print("Maximale Versuche erreicht! Anmeldung abgebrochen.")
        programmEnde()

while True:
    startmenu()

    if eingabe == "5":
        print("Du hast die Anwendung beendet")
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
                überweisangabe = float(input("Wie viel möchten sie überweisen? "))
                if überweisangabe <= 0:
                    print("Bitte gültige Zahl eingeben")
                    continue
                if überweisangabe > überweisungslimit:
                    print("Sie überschreiten die Überweisungslimite von", überweisungslimit)
                    continue
                if überweisangabe > konto["kontostand"]:
                    print("Sie haben nicht so viel auf ihrem Konto, sie haben:", konto["kontostand"])
                    continue
                konto["kontostand"] -= überweisangabe
                empfänger["kontostand"] += überweisangabe
                verlauf.append(f"Überweisung an {empfänger['name']}: -{überweisangabe} CHF")
                print(f"Sie haben {überweisangabe} Franken an", empfänger["name"], "überwiesen.")
                print("Ihr neuer Kontostand beträgt:", konto["kontostand"])
                break
            except:
                print("Bitte gültige Zahl eingeben")

        while True:
            abruchÜberweisung = input("""Was möchten sie machen
1. Hauptmenü  2. Beenden
""")
            if abruchÜberweisung == "1":
                break
            elif abruchÜberweisung == "2":
                konten_speichern(konten)
                programmEnde()
            else:
                print("Bitte 1 oder 2 wählen.")

    elif eingabe == "3":
        while True:
            try:
                auszahlangabe = float(input("Wie viel möchten sie auszahlen? "))
                if auszahlangabe <= 0:
                    print("Bitte gültige Zahl")
                    continue
                if auszahlangabe > Auszahlungslimit:
                    print("Sie überschreiten die Auszahlungslimite von", Auszahlungslimit)
                    continue
                if auszahlangabe > float(konto["kontostand"]):
                    print("Sie haben nicht so Viel auf ihrem Konto, sie haben:", konto["kontostand"],)
                    continue
                if auszahlangabe <= float(konto["kontostand"]):
                    print(f"Sie haben nun {auszahlangabe} Franken ausgezahlt, ihr Guthaben Beträgt:",(int(konto["kontostand"]) - int(auszahlangabe)))
                    konto["kontostand"] -= auszahlangabe
                    verlauf.append(f"Auszahlung: -{auszahlangabe} CHF")
                    break
            except:
                print("Bitte gültige Zahl eingeben")
                continue

        while True:
            abruchAuszahlung = input("""Was möchten sie machen
1. Hauptmenü  2. Beenden
""")
            if abruchAuszahlung == "1":
                break
            elif abruchAuszahlung == "2":
                konten_speichern(konten)
                programmEnde()
            else:
                print("Bitte 1 oder 2 wählen.")
                continue
    elif eingabe == "2":
        print("Einzahlung")
        while True:
            try:
                einzahlangabe = float(input("""Wie viel möchten sie einzahlen?, ACHTUNG: Limite Beträgt CHF.- 5000 
"""))
                if einzahlangabe >= einzahlungslimit:
                    print("Sie überschreiten die Einzahlungslimite ")
                    continue

                elif einzahlangabe <= 0:
                    print("Geben sie bitte eine gültige Zahl ein ")
                    continue
                else:
                    konto["kontostand"] += einzahlangabe
                    verlauf.append(f"Einzahlung: +{einzahlangabe} CHF")
                    print(f"Sie haben nun {einzahlangabe} Franken eingezahlt. Ihr aktueller Kontostand beträgt: ",konto["kontostand"])
                    break
            except:
                print("Bitte gültige Zahl eingeben ")
        while True:
                    abruchEinzahlung = input("""Was möchten sie machen
1. Hauptmenü  2. Beenden
""")
                    if abruchEinzahlung == "1":
                        break
                    elif abruchEinzahlung == "2":
                        konten_speichern(konten)
                        programmEnde()
                    else:
                        print("Bitte 1 oder 2 wählen.")
                        continue

    elif eingabe == "1":
        while True:
            print(konto["kontostand"])
            abruchKontostand = input("""Was möchten sie machen
1. Hauptmenü  2. Beenden
""")
            if abruchKontostand == "1":
                break
            elif abruchKontostand == "2":
                konten_speichern(konten) 
                programmEnde()
            else:
                print("Bitte 1 oder 2 wählen.")
    elif eingabe == "6":
        if len(verlauf) == 0:
            print("Noch keine Buchungen.")
        else:
            print("Ihr Verlauf:")
            for eintrag in verlauf:
                print(eintrag)
    
    konten_speichern(konten)