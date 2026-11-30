# 🚋 Leave Now

**Tür 4** im App-Adventskalender [24times26](https://github.com/24times26/mng-overview) · Freitag, 4. Dezember 2026 · Lifehelp

> Grosser Countdown, wann du los musst, um Tram oder Zug zu erwischen.

## MVP / PoC

- [ ] Haltestelle suchen (transport.opendata.ch `/locations`)
- [ ] Gehzeit in Minuten einstellen
- [ ] Nächste Abfahrten (`/stationboard`)
- [ ] Countdown «Los in 4 Min» = Abfahrt − Gehzeit − jetzt, Farbe grün/gelb/rot
- [ ] Favoriten lokal, Refresh alle 30 s

**Fertig, wenn** Für meine Haltestelle sehe ich sofort, wann ich los muss.

## Optionale Ziel-Funktionen

- [ ] Nach Linie und Richtung filtern
- [ ] Verspätungen anzeigen
- [ ] Mehrere Favoriten als Kacheln
- [ ] Ton 1 Min vor «Los» (bei offener App)
- [ ] Startbildschirm-Link pro Haltestelle (URL-Parameter)

## Rahmen

- Eine einzelne `index.html`, kein Build-Schritt, läuft im Handy-Browser
- Daten nur lokal (localStorage oder URL), kein Login, kein eigener Server
- Max. 2h aktives Prompting · geschätzt 1h
- Technik: api · Risiko: Verspätungen nur teilweise in den Daten
- Ähnlichster bekannter Titel: 70% Transit (Abfahrts-Countdown, «GO»)

## Bauen

Den Inhalt von [`PROMPT.md`](PROMPT.md) in Claude, ChatGPT oder ein anderes Modell geben und das Ergebnis als `index.html` speichern.

## Log

- Modell(e):
- Aktive Prompting-Zeit:
- Von Hand korrigiert:
- Bester Prompt:
- Link: https://24times26.github.io/04-leave-now/
