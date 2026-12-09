max_versuche = 3
tageslimit = 1000.0
überweisungslimit = 5000.0



def menu_anzeige():
    print("\n--- BANK-APP MENÜ ---")
    print("1. Kontostand anzeigen")
    print("2. Geld einzahlen")
    print("3. Geld abheben")
    print("4. Beenden")
    wahl = input("Bitte wähle eine Option (1-4): ").strip()
    return wahl