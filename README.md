<!-- Uren: werkuren-app voor mijn vader. Gewone HTML, CSS en JavaScript, geen build. Zie CLAUDE.md voor de opbouw. -->

# Uren

Een installeerbare app (PWA) in het Nederlands om de werkuren van medewerkers bij te houden. Gemaakt voor gebruik op de telefoon: grote tekst, grote knoppen, weinig tikken.

## Wat de app doet

- Uren invullen per medewerker en per dag, met begin- en eindtijd en pauze, of direct als aantal uren.
- Weekoverzicht (ISO-weken, maandag eerst) met totalen per persoon en per week.
- Medewerkers toevoegen en op inactief zetten. Oude uren blijven bewaard.
- Export naar Excel (CSV) en afdrukken op A4 liggend.
- Back-up maken en terugzetten, met een herinnering na 14 dagen.
- Werkt offline en is te installeren op het beginscherm.

Alle gegevens staan in `localStorage` op het apparaat zelf. Er is geen server of account. Twee telefoons hebben dus elk hun eigen lijst, tenzij je een back-up overzet.

## Lokaal draaien

Gewone HTML, CSS en JavaScript, dus er is niets om te bouwen of te installeren.

1. Start de testserver (Python is nodig):
   ```
   python dev-server.py
   ```
2. Open http://localhost:8123 in de browser.

De server zet caching uit, zodat je wijzigingen meteen ziet. Verhoog bij elke wijziging `VERSIE` in `sw.js`, anders blijft de oude versie hangen.

## Testen

```
node test/test.js
```

Controleert de rekenregels: uren, weken, totalen en CSV.

## Online zetten

Publiceer de hoofdmap op Netlify (map slepen naar Netlify Drop, of de GitHub-repo koppelen). Geen build-opdracht nodig.

- iPhone: Safari, Deel, Zet op beginscherm.
- Android: menu, Installeer app.
