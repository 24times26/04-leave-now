Baue die Web-App «Leave Now» als eine einzige, vollständige `index.html` (HTML, CSS und JavaScript in einer Datei).

Idee: Grosser Countdown, wann du los musst, um Tram oder Zug zu erwischen.

Muss (MVP):
- Haltestelle suchen (transport.opendata.ch `/locations`)
- Gehzeit in Minuten einstellen
- Nächste Abfahrten (`/stationboard`)
- Countdown «Los in 4 Min» = Abfahrt − Gehzeit − jetzt, Farbe grün/gelb/rot
- Favoriten lokal, Refresh alle 30 s

Fertig ist die App, wenn: Für meine Haltestelle sehe ich sofort, wann ich los muss.

Rahmen:
- Mobile-first, funktioniert auf iPhone (Safari) und Android (Chrome), grosse Touch-Flächen
- Oberfläche auf Deutsch (Schweizer Schreibweise, «ss» statt «ß»)
- Kein Build-Schritt, kein eigener Server, kein Login; Bibliotheken nur per CDN, nur wenn nötig
- Daten nur lokal (localStorage oder URL-Parameter)
- Klare Fehlermeldung, wenn eine Berechtigung oder API fehlt
- Öffentliche APIs direkt per `fetch` aus dem Browser (kein eigener Server).

Nicht bauen (kommt später): Nach Linie und Richtung filtern; Verspätungen anzeigen; Mehrere Favoriten als Kacheln; Ton 1 Min vor «Los» (bei offener App); Startbildschirm-Link pro Haltestelle (URL-Parameter).

Gib nur den kompletten Inhalt der `index.html` aus.
