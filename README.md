# GEOS Commander für FreeGEOS

GEOS Commander ist ein Zwei-Fenster-Dateimanager für PC/GEOS/FreeGEOS nach dem Vorbild von Volkov Commander beziehungsweise Norton Commander.

Das Originalprogramm stammt von **Nico Schu** (Version 1.0, Dezember 2026). Version 1.1 ist eine Weiterentwicklung von **Johannes Möller** mit bildschirmfüllendem, skalierbarem Fenster und kleineren Systemschriften auf kleinen Bildschirmen.

![GEOS Commander bei 800×600](bilder/geos-commander-800x600-vollbild.png)

## Installation

1. `fertig/vcgeos.geo` in den Ordner `WORLD` der FreeGEOS-Installation kopieren.
2. Eine ältere `vcgeos.geo` dabei ersetzen.
3. GEOS Commander aus dem World-Ordner starten.

`fertig/vcgeosec.geo` ist die EC-/Error-Checking-Fassung zum Testen. Für den normalen Einsatz ist `vcgeos.geo` vorgesehen. Es darf immer nur eine der beiden Dateien als GEOS Commander in `WORLD` liegen beziehungsweise gestartet werden.

## Neu in Version 1.1

- Das Hauptfenster startet bildschirmfüllend maximiert.
- Mit **F11** oder über **Optionen → Vollbild ein/aus** lässt es sich wiederherstellen und erneut maximieren.
- Wiederhergestellt nimmt das Fenster 90 Prozent des Desktops ein und kann frei skaliert werden.
- Beide Dateilisten teilen sich die Breite gleichmäßig und wachsen in Breite und Höhe mit dem Fenster.
- Namens-, Größen- und Datumsspalte passen sich an: Die Namensspalte wächst mit, Größe und Datum bleiben am rechten Rand. In sehr schmalen Listen fallen zuerst Datum und danach Größe weg, statt den Dateinamen unlesbar zu quetschen.
- Auf kleinen Bildschirmen – höchstens 720 Pixel breit oder höchstens 480 Pixel hoch, zum Beispiel 640×480 – verwenden Listen und Viewer automatisch die kleinste Systemschrift **Berkeley/Esquire 9 pt**.
- Bei 800×600 bleibt die eingestellte Systemschriftgröße erhalten, normalerweise 10 pt. Bei größeren Bildschirmen wird auch eine eingestellte 12-pt-Systemschrift verwendet.
- Die Listen folgen der eingestellten Systemschriftfamilie Berkeley oder Esquire.
- Der Text-/Hex-Viewer wächst mit dem Bildschirm und bleibt auch bei 640×480 vollständig mit Knopfzeile sichtbar.
- Die Auswahl bleibt beim Umschalten zwischen Vollbild und Fenster erhalten.

Die Spaltenbreiten sind exakt auf die beiden Zustände „maximiert“ und „wiederhergestellt mit 90 Prozent“ abgestimmt. Wird das Fenster von Hand auf eine deutlich andere Breite gezogen, stellt F11 die exakte Spaltenbreite wieder her.

## Schriftgröße fest vorgeben

Normalerweise ist keine Einstellung nötig. Wer die automatische Wahl überstimmen will, kann in der `GEOS.INI` eintragen:

```ini
[GeosCommander]
fontsize = 9
```

Erlaubt sind `9`, `10` und `12`. Ein ausdrücklicher Wert wird auch auf kleinen Bildschirmen nicht verändert.

## Funktionen des Originalprogramms

- zwei Verzeichnisfenster mit Laufwerkswechsel
- Sortierung nach Name, Erweiterung, Datum/Zeit und Größe
- Filter und Gruppenauswahl nach Muster
- Mehrfachauswahl, alles/keine/invertieren und Verzeichnisvergleich
- Kopieren und Verschieben, auch rekursiv
- Verzeichnis anlegen, Löschen mit Warnung, Umbenennen
- DOS-Attribute ändern
- Dateiinfo mit DOS-Name, Größe, Datum, Attributen und GEOS-Benutzernotizen
- GEOS-Programme starten
- Textdateien im Texteditor öffnen, mit Prüfung auf Binärdateien
- eingebauter Text-/Hex-Viewer mit Blättern
- eigenes Programmmenü über `[GeosCommander]` in der `GEOS.INI` (`prog1` bis `prog10`)
- Fenster tauschen und aktualisieren
- optionale blaue Listen mit weißer Schrift
- Funktionsleiste und Tastenkürzel: F2 Info, Strg+F3 Anzeigen, F4 Edit, F5 Kopieren, F6 Verschieben, F7 Ordner, F8 Löschen, F9 Name, F11 Vollbild

## Getestet

Version 1.1 wurde in Basebox mit FreeGEOS geprüft:

- 640×480, Berkeley 10 pt eingestellt → Listen/Viewer automatisch 9 pt, maximiert und wiederhergestellt
- 800×600, Berkeley 10 pt, maximiert und wiederhergestellt
- 800×600, Esquire 10 pt, maximiert und wiederhergestellt
- 1024×768, Berkeley 12 pt, maximiert und wiederhergestellt
- F11-Wechsel mit erhaltener Auswahl
- Text-Viewer und Dateiinfo bei 640×480
- Info-Dialog mit Versions- und Autorenhinweisen
- Kopieren einer Testdatei mit Hashvergleich, Umbenennen, Verzeichnis anlegen und Löschen in Wegwerf-Testordnern
- EC-Fassung bei 800×600 ohne Fehlermeldung

Beide Fassungen bauen ohne Warnungen und Fehler.

## Quellcode bauen

Der Quellcode liegt in `VCGeos/vcgeos.goc` und `VCGeos/vcgeos.gp`. Im FreeGEOS-/PC-GEOS-Quellbaum den Ordner als `Local/Appl/VCGeos` ablegen und dort bauen:

```sh
mkmf
pmake depend
pmake vcgeos.geo
pmake
```

`pmake` ohne Ziel baut zusätzlich die EC-Fassung `vcgeosec.geo`.

## Original und Lizenzhinweis

`original/VcgeosCODE.zip` enthält das unveränderte Ausgangspaket von Nico Schu mit `vcgeos.geo`, `vcgeos.goc`, `vcgeos.gp` und `vcgeos.vm`.

Im Ausgangspaket lag keine Lizenzdatei bei. Vor einer öffentlichen Weiterverbreitung sollten Nicos Erlaubnis und die gewünschte Lizenz geklärt und hier ergänzt werden.

Die im Programm eingetragene Hilfedatei `vcgeos` mit Kontext `TOC` lag dem Ausgangspaket ebenfalls nicht bei. Falls sie existiert, gehört sie noch in dieses Repository und in die Installation.
