# GEOS Commander für FreeGEOS

GEOS Commander ist ein Zwei-Fenster-Dateimanager für PC/GEOS/FreeGEOS nach dem Vorbild von Volkov Commander beziehungsweise Norton Commander.

Das Originalprogramm stammt von **Nico Schu** (Version 1.0, Dezember 2026). Version 1.2 ist eine Weiterentwicklung von **Johannes Möller**. Nico Schu erlaubt die Öffentlichmachung und die Weiterentwicklung; eine konkrete Lizenz ist noch nicht benannt und wird hier deshalb nicht erfunden.

![GEOS Commander 1.2 bei 800×600](bilder/geos-commander-800x600-vollbild.png)

## Installation

Deutsche Fassung:

1. `fertig/vcgeos.geo` in den Ordner `WORLD` der FreeGEOS-Installation kopieren.
2. Eine ältere `vcgeos.geo` dabei ersetzen.
3. GEOS Commander aus dem World-Ordner starten.

Englische Fassung: `fertig/vcgeosen.geo` ebenfalls nach `WORLD` kopieren. Sie erscheint dort als **GEOS Commander EN** und kann neben der deutschen Fassung liegen. Dafür hat sie einen eigenen Token (`GCME`, Hersteller-ID 16457) statt des deutschen Tokens (`GCMD`, Hersteller-ID 16457); mit gleichem Token würden sich beide Fassungen in der Token-Datenbank gegenseitig ersetzen.

`fertig/vcgeosec.geo` und `fertig/vcgeoenc.geo` sind die EC-/Error-Checking-Fassungen zum Testen (deutsch beziehungsweise englisch). Für den normalen Einsatz sind `vcgeos.geo` und `vcgeosen.geo` vorgesehen.

## Neu in Version 1.2

- **F5 Kopieren und F6 Verschieben fragen vorher zurück** und nennen Anzahl und Zielverzeichnis. „Nein“ kopiert beziehungsweise verschiebt nichts.
- **F6 bei gleichem Verzeichnis links und rechts** öffnet stattdessen „Umbenennen“, weil Verschieben auf sich selbst sinnlos wäre. Nach dem Umbenennen zeigen beide Fenster den neuen Namen.
- **F7 Verzeichnis anlegen** lässt sich im Eingabefeld mit **Enter** bestätigen. Dasselbe gilt für Umbenennen, Muster und Attribute.
- **Doppelklick und Enter öffnen wie im GeoManager:**
  - Verzeichnisse werden betreten, `[..]` geht eine Ebene höher.
  - Ein PC/GEOS-Programm startet.
  - Ein PC/GEOS-Dokument startet das zugehörige Programm über seinen Creator-Token und öffnet das angeklickte Dokument.
  - DOS-Dateien mit den Endungen `BAT` und `TXT` werden im eigenen Anzeigen-Fenster gezeigt und nicht ausgeführt beziehungsweise nicht im Editor geöffnet.
  - Andere DOS-Dateien folgen den Verknüpfungen in der `GEOS.INI`: Zuerst wird `[fileManager] filenameTokens` ausgewertet (Creator-Token eines GEOS-Programms, zum Beispiel Grafik-Viewer für `*.GIF`), danach `[fileManager] dosAssociations` (verknüpftes DOS-Programm). Parameter aus `[fileManager] dosParameters` werden übernommen; ein dort eingetragenes `?` wird nicht abgefragt, sondern übersprungen.
  - DOS-Programme (`EXE`/`COM`) und verknüpfte DOS-Programme starten erst nach Rückfrage, weil GEOS dafür beendet und danach neu gestartet wird.
  - Alles Übrige zeigt das Anzeigen-Fenster.
  - Die pauschalen Einträge `*` und `*.*` in `filenameTokens` werden übersprungen, damit sie nicht jede DOS-Datei vor den spezielleren Verknüpfungen abfangen.
  - Datei → Öffnen wirkt wie Doppelklick/Enter.
- **Anzeigen-Fenster deutlich größer:** Es nimmt 95 Prozent der Breite und 90 Prozent der Höhe ein; alle Knöpfe bleiben auch bei 640×480 sichtbar.
- **Versteckte Dateien sind standardmäßig ausgeblendet**, darunter Dateien mit DOS-Hidden-Attribut und GEOS-Systemdateien wie `@Directory Information`. **Optionen → Versteckte Dateien anzeigen** schaltet sie ein oder aus; der Zustand wird als `showhidden` in `[GeosCommander]` der `GEOS.INI` gespeichert. `[..]` bleibt immer verfügbar. Rekursives Kopieren und Löschen überspringt versteckte Inhalte nicht.
- **Info-Fenster im Layout von Johannes' anderen Programmen:** Datei → Info über GEOS Commander, mit Nicos Logo über Johannes' Logo, echtem OK-Knopf und ESC zum Schließen. Das eigene Info-Menü ist entfallen. Menüeinträge tragen keine eigenen drei Punkte mehr; die Oberfläche hängt sie selbst an.
- **Deutsche und englische Fassung aus einer Quelle:** `VCGeos/vcgeos.goc` enthält alle sichtbaren Texte zweisprachig. Ohne Zusatz entsteht die deutsche Fassung, mit dem Sprachschalter `VC_LANG_EN` (siehe `VCGeosEN/local.mk`) die englische. Menüs, Dialoge, Statuszeilen, Fehler und die F-Tastenleiste sind übersetzt.
- **Hilfe-Text-Vorschläge** liegen als `HILFE.TXT` und `HELP.TXT` bei (CP850, CR+LF). Das ist bewusst nur ein Textvorschlag für eine echte GEOS-Hilfe und keine Hilfedatei.

Aus Version 1.1 bleiben erhalten: Start bildschirmfüllend maximiert, **F11**/Optionen → Vollbild ein/aus, wiederhergestellt 90 Prozent des Desktops, gleich breite und mitwachsende Listen, mitwachsende Namensspalte mit Größe und Datum am rechten Rand und automatische Systemschrift Berkeley/Esquire 9 pt auf kleinen Bildschirmen (höchstens 720 Pixel breit oder höchstens 480 Pixel hoch). Die Spaltenbreiten sind exakt auf „maximiert“ und „wiederhergestellt mit 90 Prozent“ abgestimmt; nach starkem Ziehen am Fensterrand stellt F11 die exakte Spaltenbreite wieder her.

Überschreib-Verhalten beim Kopieren/Verschieben wurde nicht geändert; es gilt weiterhin das Verhalten der bisherigen Fassung beziehungsweise der Dateisystem-Funktionen.

## Einstellungen in der GEOS.INI

```ini
[GeosCommander]
fontsize = 9
showhidden = 0
listcolor = 1
prog1 = Anzeige|C:\GEOWORKS\APPL\PROGRAMM
```

- `fontsize`: erlaubt sind `9`, `10` und `12`. Ein ausdrücklicher Wert überstimmt die Automatik auch auf kleinen Bildschirmen. Ohne Eintrag gilt die Systemschriftgröße, auf kleinen Bildschirmen höchstens 9 pt.
- `showhidden`: `1` zeigt versteckte Dateien, `0` oder kein Eintrag blendet sie aus. Der Menüpunkt schreibt diesen Wert selbst.
- `listcolor`: blaue Listen mit weißer Schrift; der Menüpunkt Optionen → Listen blau/weiß schreibt den Wert selbst.
- `prog1` bis `prog10`: eigenes Programmmenü im Format `Anzeige|Pfad`.

Die DOS-Verknüpfungen stehen wie beim GeoManager in der `GEOS.INI`, zum Beispiel:

```ini
[fileManager]
filenameTokens = {
    *.GIF = "dGIF",0,"GrVr",16431
}
dosAssociations = {
    *.ABC = C:\DOS\PROGRAMM.EXE
}
```

Auf Systemen, deren `GEOS.INI` per `[paths] ini = ...` auf eine andere INI-Datei verweist, gehören die Einträge in diese tatsächlich verwendete INI-Datei beziehungsweise in die dortige `[fileManager]`-Sektion.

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
- Funktionsleiste und Tastenkürzel: F2 Info, Strg+F3 Anzeigen, F4 Edit, F5 Kopieren, F6 Verschieben, F7 Ordner, F8 Löschen, F9 Name, F11 Vollbild, Tab Fensterwechsel

## Getestet

Version 1.2 wurde in Basebox mit FreeGEOS geprüft, unter anderem:

- 800×600 und 640×480, deutsche und englische Fassung, Vollbildstart und F11
- F5-/F6-Rückfrage: „Nein“ kopiert/verschiebt nichts, „Ja“ kopiert/verschiebt
- F6 bei gleichem Verzeichnis öffnet Umbenennen; Enter bestätigt, beide Fenster zeigen danach den neuen Namen
- F7 mit Enter im Eingabefeld, F8 mit Rückfrage
- Enter/Doppelklick: GEOS-Programm startet, GeoWrite-Dokument öffnet GeoWrite mit dem Dokument, `TXT`/`BAT` im großen Anzeigen-Fenster
- Verknüpfungen: `*.GIF` öffnet den Graphics Viewer, ein eigener `filenameTokens`-Eintrag öffnet den Texteditor, ein `dosAssociations`-Eintrag fragt vor dem DOS-Start zurück; der bestätigte DOS-Start lief in Basebox bis zur DOS-Meldung „Press ENTER to return to PC/GEOS“
- versteckte Dateien aus/ein einschließlich `@Directory Information`, Zustand in der `GEOS.INI`
- Info aus dem Datei-Menü mit beiden Logos, ESC schließt; alle Menüs auf doppelte Punkte geprüft
- EC-Fassungen deutsch und englisch gestartet

Alle vier Fassungen (DE/EN, normal/EC) bauen ohne Compilerwarnungen und Fehler; der Linker meldet nur die schon bei 1.1 bekannten Segmentgrößen-Hinweise. Was Basebox nicht beweisen kann: das Verhalten auf Johannes' GlobalPC-System, das DOS-Hidden-Attribut auf einer echten DOS-Partition und Verknüpfungen seiner konkreten `GEOS.INI`.

## Quellcode bauen

Deutsche Fassung: `VCGeos/` als `Local/Appl/VCGeos` in den FreeGEOS-/PC-GEOS-Quellbaum legen und dort bauen:

```sh
mkmf
pmake depend
pmake vcgeos.geo
pmake
```

`pmake` ohne Ziel baut zusätzlich die EC-Fassung `vcgeosec.geo`.

Englische Fassung: `VCGeosEN/` als `Local/Appl/VCGeosEN` ablegen, zusätzlich `vcgeos.goc`, `vcaboutlogo.goh` und `vcnicologo.goh` aus `VCGeos/` dorthin kopieren und bauen:

```sh
mkmf
pmake depend
pmake vcgeosen.geo
pmake
```

`pmake` ohne Ziel baut die EC-Fassung `vcgeosenec.geo`; ausgeliefert wird sie als `vcgeoenc.geo`, weil `vcgeosenec.geo` unter DOS-8.3 abgeschnitten würde und mit `vcgeosen.geo` kollidieren könnte.

Nicos Logo liegt als Quelle in `bilder/nico-schu-logo.jpg`. `werkzeuge/logo-konvertieren.py` erzeugt daraus `VCGeos/vcnicologo.goh`: Ovalinneres weiß, außerhalb transparent, 216×98 Pixel. Breiter geht es nicht ohne Weiteres: Bei 252 Pixel Breite stürzte der Linker ab, deshalb liegt das Logo in einer eigenen Ressource.

## Original, Hilfe und Lizenzhinweis

`original/VcgeosCODE.zip` enthält das unveränderte Ausgangspaket von Nico Schu mit `vcgeos.geo`, `vcgeos.goc`, `vcgeos.gp` und `vcgeos.vm`.

Nico Schu erlaubt die Öffentlichmachung und die Weiterentwicklung. Eine konkrete Lizenz ist noch nicht benannt; siehe `LIZENZ.TXT`.

Die im Programm eingetragene Hilfedatei `vcgeos` mit Kontext `TOC` lag dem Ausgangspaket nicht bei. Falls sie existiert, gehört sie noch in dieses Repository und in die Installation; bis dahin sind `HILFE.TXT` und `HELP.TXT` nur Textvorschläge.
