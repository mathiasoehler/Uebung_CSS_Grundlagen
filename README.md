# Übung CSS Grundlagen

Elf CSS-Übungen im Format des Moodle-Prüfungsszenarios: HTML ist fix, das CSS wird ergänzt, bis das Zielbild stimmt.

Einstieg: `aufgaben.html` im Browser öffnen. Dort stehen pro Übung Lernziele, Vorgaben, Zielbilder, eine Denkfrage mit Antwort und die Links zur Übung und zur Lösung.

Fragen, die beim Lösen auftauchen, werden in `FRAGEN.md` mit Kurzantwort gesammelt, pro Übung ein Abschnitt.

| Nr | Thema | Zeit |
|---|---|---|
| 01 | Selektoren und Spezifität | 15 min |
| 02 | Box-Modell | 15 min |
| 03 | Typografie und Farben | 15 min |
| 04 | Flexbox Grundlagen | 15 min |
| 05 | Flexbox Vertiefung | 20 min |
| 06 | Grid Grundlagen | 15 min |
| 07 | Grid Vertiefung | 20 min |
| 08 | Positionierung | 15 min |
| 09 | Media Queries, Mobile First | 20 min |
| 10 | Prüfungssimulation mit Korrekturschlüssel | 20 min |
| 11 | Prüfungssimulation 2, Flexbox-Artikel wie im Moodle-Szenario | 20 min |

Pro Ordner: `index.html` (nicht verändern), `style.css` (Arbeitsdatei mit nummerierten Blöcken), `loesung.css`, `loesung.html`, `ziel-*.png`.

Vorschau im Claude-Browser über die launch.json-Konfiguration `webg-css` (Port 8758). Im normalen Chrome genügt ein Doppelklick auf die Datei.

Zielbilder neu rendern, falls eine Lösung geändert wird:

```
py -I render.py <ordner>/loesung.html 1200 900 <ordner>/ziel-desktop.png
py -I render.py <ordner>/loesung.html 480 900 <ordner>/ziel-mobil.png
```

Headless Chrome hat eine Mindestbreite von 512 Pixel. Ein direkter Aufruf mit `--window-size=480,900` legt die Seite 512 Pixel breit an und schneidet das Bild rechts ab. `render.py` umgeht das mit einem iframe in der gewünschten Breite. Die Bilder bei 480 Pixel von Übung 09, 10 und 11 wurden am 16.12.2026 damit neu erzeugt.
