# Pyhton Projekt Modul 319
Eine Konto-Verwaltung(Simulierte Bank-App) in Python für mehrere Benutzer. Jedes Konto ist mit einer PIN geschützt.
Benutzer können Geld einzahlen, abheben und an andere Konten überweisen. Dabei gelten Limiten,
und alle Buchungen werden in einem Verlauf gespeichert, der sich filtern lässt.

## Funktionen
- **Mehrere Konten**: Jedes Konto hat Kontonummer, Inhaber, PIN und Kontostand
- **Login mit PIN**: maximal 3 Versuche, danach wird das Konto gesperrt
- **Einzahlen**: nur positive Beträge
- **Abheben**: Prüfung von Kontostand und Tageslimit (z. B. 1000 CHF pro Tag)
- **Überweisen**: von einem Konto auf ein anderes, mit Prüfung von Zielkonto, Guthaben und Überweisungslimit
- **Kontostand anzeigen**
- **Verlauf anzeigen**: alle Buchungen, filterbar nach Art (Einzahlung, Auszahlung, Überweisung) oder nach Mindestbetrag
- **Fehlerbehandlung**: Falsche Eingaben führen nicht zum Absturz, sondern zu einer verständlichen Meldung


## Starten
```
python Bank.py
```
