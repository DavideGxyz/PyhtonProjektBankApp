# Kosondi - Bank App

## Python Projekt Modul 319
Eine Konto-Verwaltung (simulierte Bank-App) in Python für mehrere Benutzer. Jedes Konto ist mit einer PIN geschützt.
Benutzer können ihren Kontostand anzeigen, Geld einzahlen, auszahlen und an andere Konten überweisen. Dabei gelten Limiten,
die Kontostände werden in einer Textdatei gespeichert und alle Buchungen werden in einem Verlauf angezeigt.

## Funktionen
- **Mehrere Konten**: Jedes Konto hat Kontonummer, Inhaber, PIN und Kontostand (gespeichert in `Konten.txt`)
- **Login mit PIN**: maximal 3 Versuche, danach wird das Programm beendet
- **Kontostand anzeigen**
- **Einzahlen**: nur positive Beträge, Limite CHF 5000 pro Einzahlung
- **Auszahlen**: Prüfung vom Kontostand, Limite CHF 1000 pro Auszahlung
- **Überweisen**: auf ein anderes Konto, mit Prüfung von Zielkonto, Guthaben und Limite CHF 5000 pro Überweisung
- **Verlauf**: zeigt alle Einzahlungen, Auszahlungen und Überweisungen seit der Anmeldung (wird nicht gespeichert)
- **Speichern**: Änderungen am Kontostand werden beim Beenden in `Konten.txt` gespeichert
- **Fehlerbehandlung**: Falsche Eingaben führen nicht zum Absturz, sondern zu einer verständlichen Meldung


## Starten
```
python Bank.py
```
