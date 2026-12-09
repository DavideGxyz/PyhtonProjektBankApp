import sys

max_versuche = 3
tageslimit = 1000.0
überweisungslimit = 5000.0
versuche = 0

konten = [
    {"nummer": "001", "name": "Leon Kosumi", "pin": "56321", "kontostand": 67.0},
    {"nummer": "002", "name": "Davide Gisondi", "pin": "83200", "kontostand": 59_000.0},
    {"nummer": "003", "name": "Max Mustermann", "pin": "67067", "kontostand": 10_000_000.0}]

def menu_anzeige():
    print("\n--- BANK-APP MENÜ ---")
    print("1. Kontostand anzeigen")
    print("2. Geld einzahlen")
    print("3. Geld abheben")
    print("4. Beenden")
    wahl = input("Bitte wähle eine Option (1-4): ").strip()
    return wahl


while True:
    eingabe = input("""Willkommen zu Kosondi
Was möchten Sie machen?
1. Kontostand   2. Einzahlen  3. Auszahlen  4. Beenden
""")
    if eingabe == "4":
        print("Du hast die Anwendung beendet")
        sys.exit()
        
    
    if versuche == max_versuche:
        print("Maximale Versuche erreicht!")
        sys.exit()
