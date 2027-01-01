# GEOS Commander für FreeGEOS

GEOS Commander ist ein Zwei-Fenster-Dateimanager für PC/GEOS/FreeGEOS nach dem Vorbild von Volkov Commander beziehungsweise Norton Commander.

Das Originalprogramm stammt von **Nico Schu** (Version 1.0, Dezember 2026). Version 1.4.4 ist eine Weiterentwicklung von **Johannes Möller**. Nico Schu erlaubt die Öffentlichmachung und die Weiterentwicklung und hat die **MIT-Lizenz** gewählt; siehe `LICENSE`.

![GEOS Commander 1.4.4 mit deutscher Hilfe von Nico Schu in Esquire](bilder/geos-commander-1.4.4-hilfe-fenster.png)

![Inhaltsverzeichnis der Hilfe mit Dreiecken vor den Themen](bilder/geos-commander-1.4.4-hilfe-esquire-toc.png)

![GEOS Commander 1.4.1 mit Mini-Icons und Norton-Farben](bilder/geos-commander-1.4.1-mini-icons-norton.png)

![GEOS Commander 1.4 mit Mini-Icons in Standardfarben](bilder/geos-commander-1.4-mini-icons.png)

![GEOS Commander EN 1.4 with mini icons at 640x480](bilder/geos-commander-en-1.4-mini-icons-640x480.png)

![Menü Links mit den Ansichten](bilder/geos-commander-menu-links.png)

![Quick View rechts](bilder/geos-commander-quick-view.png)

## Installation

Deutsche Fassung:

1. `fertig/vcgeos.geo` in den Ordner `WORLD` der FreeGEOS-Installation kopieren.
2. Eine ältere `vcgeos.geo` dabei ersetzen.
3. `fertig/VCGEOS.000` (deutsche Hilfedatei von Nico Schu) in den Ordner `USERDATA\HELP` kopieren. Dort sucht die Oberfläche die im Programm eingetragene Hilfedatei `vcgeos` mit dem Kontext `TOC`; ohne diese Datei zeigt das Fragezeichen keine Hilfe.
4. GEOS Commander aus dem World-Ordner starten.

Englische Fassung: `fertig/vcgeosen.geo` ebenfalls nach `WORLD` kopieren. Sie erscheint dort als **GEOS Commander EN** und kann neben der deutschen Fassung liegen. Dafür hat sie einen eigenen Token (`GCME`, Hersteller-ID 16457) statt des deutschen Tokens (`GCMD`, Hersteller-ID 16457); mit gleichem Token würden sich beide Fassungen in der Token-Datenbank gegenseitig ersetzen.

`fertig/vcgeosec.geo` und `fertig/vcgeoenc.geo` sind die EC-/Error-Checking-Fassungen zum Testen (deutsch beziehungsweise englisch). Für den normalen Einsatz sind `vcgeos.geo` und `vcgeosen.geo` vorgesehen.

## Neu in Version 1.4.4

- **Hilfe als Textdatei (1. Januar 2027):** Nicos Hilfetext liegt jetzt als `hilfe/vcgeos.txt` (UTF-8) vor; `werkzeuge/hilfe.py` (von Nico per Pull Request Nr. 7, ergänzt um Schriftwahl und Tabellenzeilen) baut daraus die fertige Hilfe:
  `python3 werkzeuge/hilfe.py hilfe/vcgeos.txt vcgeos fertig/VCGEOS.000 Esquire`
  Behoben: „Kurz“ steht wieder mit Abstand in der Tabelle der Seite „Fenster“. „Viewer (Anzeigen)“ öffnet jetzt eine eigene, neue Seite; „Öffnen und Geos.ini“ hat einen eigenen Eintrag im Inhaltsverzeichnis (Kontext `Oeffnen`). Tippfehler sind berichtigt und die Namen von Menüs und Knöpfen an das Programm angeglichen (zum Beispiel „Gewähltes Programm aufnehmen“, „Baumdiagramm“, „Quick View“, „Notiz ändern“). In Basebox geprüft: Inhaltsverzeichnis und alle elf Themen. Die GeoWrite-Quelle `VCGeos/Hilfequelle/VCGEOS.000` bleibt auf dem Stand davor; gepflegt wird ab jetzt die Textdatei.
- **Hilfe in Esquire (31. Dezember 2026):** Auf Vorschlag von Nico Schu verwenden die Textstile der deutschen Hilfe (Quelle und compilierte Datei) jetzt Esquire statt Berkeley. Die Schrift ist dünner und schmaler, Umlaute wie ü bleiben gut lesbar. Der Text ist unverändert. In Basebox geprüft: Inhaltsverzeichnis und alle Themen öffnen sich.
- **KI-Zeile im Info-Fenster:** zusätzlich „Programmiert mit Hilfe von KI (Muse, ChatGPT und Claude)“ (englisch „Programmed with the help of AI (Muse, ChatGPT and Claude)“). Nicos Credit, nur Nicos Logo und seine deutsche Hilfe (`fertig/VCGEOS.000` nach `USERDATA\HELP`) bleiben unverändert. Keine Funktionsänderung.

## Neu in Version 1.4.3

- **Aktualisierte deutsche Hilfedatei von Nico Schu – Dankeschön an Nico!** Sein Pull Request Nr. 6 bringt GeoWrite-Quelle und compilierte Hilfe auf den Stand von 1.4.2. Übernommen wie bisher: `fertig/VCGEOS.000` gehört nach `USERDATA\HELP`, Quelle unter `VCGeos/Hilfequelle/VCGEOS.000`. Die Fließtext-Stile verwenden wieder die Systemschrift Berkeley, damit Umlaute wie ü lesbar bleiben (siehe 1.4.2).
- **Hilfe im Original-Layout geprüft (27. Dezember 2026):** Nicos Hilfe braucht keine Neu-Erzeugung: Vor jeder der zehn klickbaren Themenzeilen im Inhaltsverzeichnis steht bereits ein echtes blaues Grafik-Dreieck wie in den Originalhilfen, und die Überschrift jeder der elf Hilfeseiten (Kontexte `TOC`, `WasIst`, `Fenster`, `Optionen`, `Tasten`, `Dateien`, `View`, `Text`, `Verz`, `Benutzer`, `Hinweis`) trägt den Absatzrahmen nur am unteren Rand, 2 Pt stark. Text, Themen und Kontexte sind unverändert; der Text der GeoWrite-Quelle und der compilierten Hilfe ist seitenweise bytegleich, Fließtext und Themen in Berkeley, echte Umlaute. In Basebox geprüft: F1 öffnet das Inhaltsverzeichnis, „Ordner vergleichen“ und „Hinweis und Info“ öffnen ihre Seiten, Schließen und erneutes F1 gehen.
- **„Ordner“ statt „Verzeichnis“:** Auf Johannes' Wunsch heißt es in der deutschen Oberfläche (Menüs, Dialoge, Status, Meldungen, z. B. „Ordner anlegen“, „Ordnerinfo bearbeiten (dirinfo)“, „Ordnerinformation“, „die Ordner sind gleich“), in der deutschen Hilfe und in der deutschen Doku jetzt durchgehend „Ordner“. Nur „Inhaltsverzeichnis“ bleibt, weil es kein Ordner ist. Die englische Fassung ist unverändert („directory“). Keine Funktionsänderung.

## Neu in Version 1.4.2

- **Deutsche Hilfedatei von Nico Schu – Dankeschön an Nico!** Sein Pull Request Nr. 5 bringt die echte GEOS-Hilfe, die dem Ausgangspaket noch fehlte: GeoWrite-Quelle unter `VCGeos/Hilfequelle/VCGEOS.000` und die compilierte Hilfedatei `fertig/VCGEOS.000` (21.080 Byte). Sie gehört nach `USERDATA\HELP`; danach öffnet das Fragezeichen im Fenster die deutsche Hilfe mit Inhaltsverzeichnis (Kontext `TOC`).
- **Umlaut-Korrektur in der Hilfe:** Im Hilfetext stand bereits richtig „Benutzermenü“ und „Im Menü Optionen“, aber die ursprünglich eingetragene Schrift URW Sans wurde auf Systemen ohne diese Schrift so ersetzt, dass das ü wie eine „0“ aussah („Benutzermen0“). Die Fließtext-Stile der Hilfe (Quelle und compilierte Datei) verwenden deshalb jetzt die Systemschrift Berkeley; der Text selbst ist unverändert, das ü ist nun lesbar.
- **Grenze:** Eine englische Hilfedatei gibt es noch nicht. Die englische Fassung verweist auf dieselbe Hilfedatei `vcgeos`; ist sie installiert, erscheint auch dort die deutsche Hilfe.

## Neu in Version 1.4.1

- **Speicherfehler der Mini-Icons behoben:** Version 1.4 konnte beim Öffnen eines großen Ordners (Johannes: DOCUMENT mit 134 Einträgen, WORLD daneben, Norton-Farben) mit „Kann lokalen Speicher …“ im Kernel abbrechen. Ursache: Jede sichtbare Zeile trug eine eigene Kopie ihres Icons im lokalen Heap der Oberfläche; ein Tool-Icon ist mit Palette rund 1 KByte groß, bei rund 38 Zeilen je Fenster also rund 76 KByte allein für die beiden Listen, dazu ein fest verriegelter 16-KByte-Icon-Puffer und `heapspace 14000`.
- **Verweis statt Kopie:** Jedes Icon wird jetzt einmal als Bitmap in einem eigenen, auslagerbaren Block abgelegt (höchstens 32 Tokens, höchstens 24 KByte); die Zeile verweist nur noch darauf und ist wieder so klein wie eine Textzeile. Fehlschläge (kein Speicher, unbekannte Icon-Zeichnung, Grenze erreicht) ergeben eine bündige Zeile ohne Icon statt eines Kernel-Fehlers. `heapspace` ist zurück auf dem bewährten Wert 6000 der Version 1.3.1.
- **Grenze:** Icons werden mit höchstens 16 Farben angefordert; auf 256-Farben-Systemen können sie geringfügig anders aussehen als in 1.4. Der Fehler von 1.4 ließ sich in Basebox auch mit 4 MByte und 420 + 320 Einträgen in beiden Fenstern nicht nachstellen; 1.4.1 ist dort mit denselben großen Ordnern, Ansichtwechseln, Icons an/aus und Norton-Farben an/aus geprüft. Der entscheidende Test bleibt Johannes' System: DOCUMENT per Doppelklick öffnen.

## Neu in Version 1.4

- **Mini-Icons in der Dateiliste:** In der Ansicht mit PC/GEOS-Langnamen steht vor jedem Eintrag das echte Mini-Icon (Tool-Icon, bis 15×15) aus der Token-Datenbank: Ordner mit dem System-Ordner-Icon, GEOS-Programme mit ihrem eigenen Icon, GEOS-Dokumente mit dem Icon ihres Erzeuger-Programms (z. B. GeoWrite), DOS-Dateien mit dem Icon aus den `[fileManager] filenameTokens` der GEOS.INI (z. B. Textdateien) beziehungsweise dem System-Standard-Icon. Findet sich kein Icon, bleibt die Einrückung gleich, damit die Namen bündig stehen.
- **Nur in der Langnamen-Ansicht:** Die Ansichten DOS-Dateinamen (8.3) und Windows-Langnamen bleiben unverändert ohne Icons; Status, Baumdiagramm und Quick View ebenfalls.
- **Abschaltbar:** Optionen → **Mini-Icons anzeigen** (englisch **Show mini icons**), gespeichert als `showicons` in `[GeosCommander]`; ohne Eintrag sind die Icons an.
- **Leistung:** Token, Erzeuger-Token und Dateityp kommen mit dem einen Ordner-Scan (`FEA_TOKEN`/`FEA_CREATOR`/`FEA_FILE_TYPE`); Icons werden je Token zwischengespeichert und nicht bei jedem Zeichnen neu aus der Datenbank geholt. Die Zeilenhöhe wächst nur in der Icon-Ansicht auf mindestens 16 Pixel, damit die Icons nicht abgeschnitten werden; auch bei 9 pt und 640×480 geprüft.
- **Grenzen:** Nur echte kleine Tool-Icons bis 16×16 werden gezeigt; ein Programm, das nur ein großes Icon hat, bekommt das Standard-Icon statt eines verkleinerten Nachbaus. Der Zwischenspeicher fasst seit 1.4.1 höchstens 32 Tokens beziehungsweise 24 KByte geteilte Bitmaps; darüber hinaus bleiben weitere Einträge ohne Icon, aber bündig eingerückt. Keine Icons in der DOS-/Windows-Ansicht, damit diese Ansichten exakt wie bisher aussehen.

## Neu in Version 1.3.1

- **Nicos Pull Request Nr. 3 geprüft und angepasst übernommen – Dankeschön an Nico!**
- **Segmente optimiert:** Die Hilfsansichten (Status, Baumdiagramm, Quick View, dirinfo) liegen jetzt in einem eigenen Code-Segment `VCGEOS_AUX`. In der Normalfassung sinkt `VCGEOS_CORE` dadurch von 10.460 auf 6.709 Byte; keine Ressource meldet mehr „very large“ (EC-Fassungen bleiben naturgemäß größer).
- **Logo gepackt:** Nicos Logo ist PackBits-komprimiert und pixelgleich zur bisherigen Fassung (nur Blau/Weiß, innen weiß, außen transparent, 216×98). Die Ressource `NicoResource` sinkt von 13.268 auf 4.848 Byte; die deutsche Fassung wird insgesamt 8.150 Byte kleiner (60.636 → 52.486 Byte).
- **Größere Pfadpuffer:** `PATH_BUFFER_SIZE + 80` statt `+ 40`, damit volle Pfade bei einer Installation in einem Unterordner (Nicos Ensemble) nicht überlaufen. Zusätzlich wird ein zu langer Pfad nicht mehr in den kleineren Fenster-Pfadpuffer kopiert.
- **Angepasst statt unverändert:** `GA_READ_ONLY` im Anzeigen-Fenster behält sein `@default` wie in allen Systemquellen; das Entfernen hätte Standard-Attribute des Objekts gestrichen, ohne einen Vorteil zu bringen.

## Neu in Version 1.3

Nach Johannes' Norton-Commander-5.5-Screenshots:

- **Norton-Farben:** Optionen → **Norton-Farben** schaltet zwischen Standardoberfläche und NC-Farben um: Listen tiefblau, Dateinamen hellcyan, Ordner weiß, Überschriften gelb, Auswahl als cyan Balken mit schwarzer Schrift. Menüs und Knöpfe bleiben echte Elemente der Systemoberfläche. Gespeichert als `nortoncolors` in `[GeosCommander]`; ein alter `listcolor`-Eintrag wird weiterhin gelesen. Grenze: Bei Mehrfachauswahl färbt die Liste alle gewählten Zeilen cyan; gelbe Schrift nur für markierte Dateien wie im NC ist damit nicht ehrlich darstellbar.
- **Menüs Links und Rechts** (englisch Left/Right) mit getrennter Ansicht je Fenster, gespeichert als `leftview`/`rightview`:
  - **Kurz:** nur Namen, kompakt einspaltig (mehrspaltig würde die Zuordnung Zeile = Datei und damit die Auswahl brechen).
  - **Voll:** Name, Größe und Datum wie bisher.
  - **Breit:** Name und Größe, mehr Platz für lange Namen.
  - **Status:** Laufwerk gesamt/frei, Datenträgername, Dateien/Ordner/Bytes im Ordner und die Ordnerinformation (dirinfo). Systemspeicher zeigt der NC; ein verlässlicher Wert war hier nicht ermittelbar und wird nicht erfunden.
  - **Baumdiagramm:** Ordnerbaum ab Wurzel (bis 64 Zeilen, Tiefe 4); Auswahl plus Enter oder Doppelklick wechselt in den Ordner und zeigt dort wieder Voll.
  - **Quick View:** Vorschau der im anderen Fenster gewählten Datei (Textanfang mit CP850-/UTF-8-Umlauten, sonst Dateiinfo); folgt der Auswahl im anderen Fenster.
  - Nicht übernommen, weil ohne echte Funktion nur Attrappe: **Komprimierte Datei**, **Verbinden** und **Dateisuche-Fenster**. Sortierung, Filter, Neu lesen und Laufwerk stehen weiterhin in den Menüs Sortierung/Auswahl/Datei und werden nicht doppelt angeboten.
  - In Status/Baum/Quick View sind Dateioperationen gesperrt und erklären sich per Meldung, statt eine Textzeile als Datei zu missverstehen. Als Zielordner (F5/F6) gilt das Fenster weiterhin.
- **dirinfo:** Datei `DIRINFO` im jeweiligen Ordner wird im Status-Fenster angezeigt, sonst steht dort „Keine "dirinfo"-Datei in diesem Ordner.“ Datei → **Ordnerinfo bearbeiten (dirinfo)** legt sie an oder bearbeitet sie mehrzeilig; gespeichert wird als native DOS-Datei in CP850 mit CR+LF, damit auch der Norton Commander sie liest. Gelesen wird CP850-, UTF-8- und GEOS-Zeichensatz-tolerant, auch ohne Zeilenende am Schluss (Johannes' Beispiel „GlobalPC 3.0“).
- **Benutzermenü:** Das frühere Menü Programme heißt jetzt **Benutzermenü** (englisch User menu). PC/GEOS-Programm in der Liste wählen, Benutzermenü → **Gewähltes Programm aufnehmen**; danach steht es im Menü und startet per Klick. Entfernen geht mit derselben Auswahl über **Gewähltes Programm entfernen**. Gespeichert als `prog1` bis `prog10` im Format `Anzeige|Pfad`.

## Neu in Version 1.2.4

- **Nicos Pull Request Nr. 1 geprüft und angepasst übernommen – Dankeschön an Nico!** Das Anzeigen-Fenster ist jetzt **schreibgeschützt**: Tippen, Rücktaste und Entf verändern den angezeigten Text nicht mehr; Markieren, Rollen und Blättern gehen weiterhin, Bearbeiten bleibt Aufgabe von F4.
- **Anzeigen-Fenster etwas kleiner:** 90 × 85 Prozent statt 95 × 90 Prozent (Nico schlug 80 × 80 vor; als Mittelweg bleibt bei 640×480 die Hex-Ansicht ohne Umbruch und mehr Text pro Seite sichtbar). Kein grauer Leerbereich, alle Knöpfe sichtbar.
- **Lange Pfade werden in der Pfadzeile in der Mitte gekürzt** (`C:\...\Rest [*.*]`), damit sie die Listen nicht verbreitern. Nicos feste Begrenzung auf 46 Zeichen schnitt dagegen das Pfadende samt Filterangabe ab, obwohl im Panel noch Platz war; jetzt richtet sich die Länge nach der sichtbaren Panelbreite.

## Neu in Version 1.2.3

- **Info-Fenster kompakter:** Johannes' rundes JME-Logo ist entfernt, weil beide Logos zusammen auf kleinen Bildschirmen zu hoch für das Fenster waren. Nur Nicos blau-weißes Logo bleibt; Info-Text mit Herkunfts- und Copyright-Zeilen, OK-Knopf und ESC unverändert. Die ungenutzte Logo-Datei `vcaboutlogo.goh` ist entfallen.

## Neu in Version 1.2.2

- **Nicos Logo im Info-Fenster ist jetzt blau/weiß** statt gelb/braun. Ursache waren falsche Farb Indizes in der Logo-Bitmap (4 = Rot, 6 = Braun, 12 = Hellrot, 14 = Gelb); jetzt werden die echten GEOS-Farben C_BLUE, C_LIGHT_BLUE und C_LIGHT_CYAN verwendet, innen weiterhin weiß, außen transparent.

## Neu in Version 1.2.1

- **Eingabedialoge setzen den Cursor sofort ins Textfeld:** Bei **F7 Ordner anlegen**, **F9 Umbenennen** (auch F6 bei gleichem Ordner), **Filter/Gruppe wählen** und der Benutzernotiz in der Dateiinfo kann man ohne Mausklick sofort tippen; Enter bestätigt weiterhin, ESC bricht ab.
- **Kein grauer Leerbereich mehr im Anzeigen-Fenster:** Die Texthöhe wird beim Öffnen an die Bildschirmhöhe angepasst statt fest auf 48 Zeilen begrenzt zu bleiben. Textfläche und Knopfleiste füllen das Fenster bei kleinen und großen Bildschirmen; alle Knöpfe bleiben sichtbar.

## Neu in Version 1.2

- **F5 Kopieren und F6 Verschieben fragen vorher zurück** und nennen Anzahl und Zielordner. „Nein“ kopiert beziehungsweise verschiebt nichts.
- **F6 bei gleichem Ordner links und rechts** öffnet stattdessen „Umbenennen“, weil Verschieben auf sich selbst sinnlos wäre. Nach dem Umbenennen zeigen beide Fenster den neuen Namen.
- **F7 Ordner anlegen** lässt sich im Eingabefeld mit **Enter** bestätigen. Dasselbe gilt für Umbenennen, Muster und Attribute.
- **Doppelklick und Enter öffnen wie im GeoManager:**
  - Ordner werden betreten, `[..]` geht eine Ebene höher.
  - Ein PC/GEOS-Programm startet.
  - Ein PC/GEOS-Dokument startet das zugehörige Programm über seinen Creator-Token und öffnet das angeklickte Dokument.
  - DOS-Dateien mit den Endungen `BAT` und `TXT` werden im eigenen Anzeigen-Fenster gezeigt und nicht ausgeführt beziehungsweise nicht im Editor geöffnet.
  - Andere DOS-Dateien folgen den Verknüpfungen in der `GEOS.INI`: Zuerst wird `[fileManager] filenameTokens` ausgewertet (Creator-Token eines GEOS-Programms, zum Beispiel Grafik-Viewer für `*.GIF`), danach `[fileManager] dosAssociations` (verknüpftes DOS-Programm). Parameter aus `[fileManager] dosParameters` werden übernommen; ein dort eingetragenes `?` wird nicht abgefragt, sondern übersprungen.
  - DOS-Programme (`EXE`/`COM`) und verknüpfte DOS-Programme starten erst nach Rückfrage, weil GEOS dafür beendet und danach neu gestartet wird.
  - Alles Übrige zeigt das Anzeigen-Fenster.
  - Die pauschalen Einträge `*` und `*.*` in `filenameTokens` werden übersprungen, damit sie nicht jede DOS-Datei vor den spezielleren Verknüpfungen abfangen.
  - Datei → Öffnen wirkt wie Doppelklick/Enter.
- **Anzeigen-Fenster deutlich größer:** Es nahm 95 Prozent der Breite und 90 Prozent der Höhe ein (seit 1.2.4: 90 × 85 Prozent); alle Knöpfe bleiben auch bei 640×480 sichtbar.
- **Versteckte Dateien sind standardmäßig ausgeblendet**, darunter Dateien mit DOS-Hidden-Attribut und GEOS-Systemdateien wie `@Directory Information`. **Optionen → Versteckte Dateien anzeigen** schaltet sie ein oder aus; der Zustand wird als `showhidden` in `[GeosCommander]` der `GEOS.INI` gespeichert. `[..]` bleibt immer verfügbar. Rekursives Kopieren und Löschen überspringt versteckte Inhalte nicht.
- **Info-Fenster im Layout von Johannes' anderen Programmen:** Datei → Info über GEOS Commander, mit Nicos Logo über Johannes' Logo, echtem OK-Knopf und ESC zum Schließen. Das eigene Info-Menü ist entfallen. Menüeinträge tragen keine eigenen drei Punkte mehr; die Oberfläche hängt sie selbst an.
- **Deutsche und englische Fassung aus einer Quelle:** `VCGeos/vcgeos.goc` enthält alle sichtbaren Texte zweisprachig. Ohne Zusatz entsteht die deutsche Fassung, mit dem Sprachschalter `VC_LANG_EN` (siehe `VCGeosEN/local.mk`) die englische. Menüs, Dialoge, Statuszeilen, Fehler und die F-Tastenleiste sind übersetzt.
- **Ansicht mit drei Namensarten:** Das neue Menü **Ansicht** (englisch **View**) schaltet zwischen **PC/GEOS-Langnamen** (Standard, wie bisher), **DOS-Dateinamen (8.3)** und **langen Windows-Dateinamen** um, wie es die neue FreeGEOS-Version bietet. Der aktive Modus ist mit gefüllter Raute markiert und wird als `namemode` in `[GeosCommander]` der `GEOS.INI` gespeichert; ohne Eintrag gelten die PC/GEOS-Langnamen. Listen, Pfadzeile, Statuszeile, Dateiinfo (zeigt alle drei Namen), Umbenennen, Viewer-Titel und Fehlermeldungen folgen der gewählten Ansicht; Sortierung, Filter und Gruppenauswahl arbeiten mit den angezeigten beziehungsweise allen drei Namen. Intern arbeiten alle Dateioperationen weiterhin mit dem PC/GEOS-Namen, damit die Anzeige nichts brechen kann. Bestätigt man im Umbenennen-Dialog den unveränderten DOS-Kurznamen, bleibt der Langname erhalten. Technisch: `FEA_NAME` ist der GEOS-Langname, `FEA_DOS_NAME` mit 13 Byte Puffer liefert den 8.3-Kurznamen und mit 36 Byte den Windows-Langnamen (bis zur GEOS-Grenze von 32 Zeichen); die Einzelabfrage für den Windows-Namen ist nötig, weil `FileEnum` denselben Attributtyp zweimal nur mit der ersten Puffergröße liefert.
- **Unterstrichene Hotkey-Buchstaben (Mnemonics)** in allen Menütiteln und Menüeinträgen, deutsch und englisch, dazu in Dialog-Knöpfen, wo es üblich ist. Beispiel: Alt+i öffnet „Ansicht“, dann d/w/p wählt DOS-/Windows-/PC/GEOS-Namen; Alt+d, k kopiert. Keine doppelten Ellipsen.
- **Richtige deutsche Umlaute** in allen sichtbaren deutschen Texten (Öffnen, Löschen, Größe, Einträge, gewählt, „Info über“, „für“, Johannes Möller, ©) statt ae/oe/ue. Die Quelle bleibt ASCII; Umlaute stehen als Oktal-Escapes im GEOS-Zeichensatz (obere Hälfte wie Mac Roman, z. B. `\232` = ö, `\237` = ü, `\247` = ß), damit beide Sprachfassungen aus einer Datei bauen.
- **Hilfe-Text-Vorschläge** liegen als `HILFE.TXT` und `HELP.TXT` bei (CP850, CR+LF). Das ist bewusst nur ein Textvorschlag für eine echte GEOS-Hilfe und keine Hilfedatei.

Aus Version 1.1 bleiben erhalten: Start bildschirmfüllend maximiert, **F11**/Optionen → Vollbild ein/aus, wiederhergestellt 90 Prozent des Desktops, gleich breite und mitwachsende Listen, mitwachsende Namensspalte mit Größe und Datum am rechten Rand und automatische Systemschrift Berkeley/Esquire 9 pt auf kleinen Bildschirmen (höchstens 720 Pixel breit oder höchstens 480 Pixel hoch). Die Spaltenbreiten sind exakt auf „maximiert“ und „wiederhergestellt mit 90 Prozent“ abgestimmt; nach starkem Ziehen am Fensterrand stellt F11 die exakte Spaltenbreite wieder her.

Überschreib-Verhalten beim Kopieren/Verschieben wurde nicht geändert; es gilt weiterhin das Verhalten der bisherigen Fassung beziehungsweise der Dateisystem-Funktionen.

## Einstellungen in der GEOS.INI

```ini
[GeosCommander]
fontsize = 9
showhidden = 0
namemode = 0
nortoncolors = 1
leftview = 0
rightview = 3
prog1 = Anzeige|C:\GEOWORKS\APPL\PROGRAMM
```

- `fontsize`: erlaubt sind `9`, `10` und `12`. Ein ausdrücklicher Wert überstimmt die Automatik auch auf kleinen Bildschirmen. Ohne Eintrag gilt die Systemschriftgröße, auf kleinen Bildschirmen höchstens 9 pt.
- `showhidden`: `1` zeigt versteckte Dateien, `0` oder kein Eintrag blendet sie aus. Der Menüpunkt schreibt diesen Wert selbst.
- `namemode`: `0` = PC/GEOS-Langnamen (Standard ohne Eintrag), `1` = DOS-Dateinamen (8.3), `2` = lange Windows-Dateinamen. Das Menü Ansicht/View schreibt den Wert selbst.
- `nortoncolors`: `1` = Norton-Farben; Optionen → Norton-Farben schreibt den Wert selbst. Der alte Schlüssel `listcolor` wird als Rückfall gelesen.
- `leftview`/`rightview`: Ansicht links/rechts, `0` = Voll, `1` = Kurz, `2` = Breit, `3` = Status, `4` = Baumdiagramm, `5` = Quick View. Die Menüs Links/Rechts schreiben die Werte selbst.
- `prog1` bis `prog10`: Benutzermenü im Format `Anzeige|Pfad`.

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

- zwei Ordnerfenster mit Laufwerkswechsel
- Sortierung nach Name, Erweiterung, Datum/Zeit und Größe
- Filter und Gruppenauswahl nach Muster
- Mehrfachauswahl, alles/keine/invertieren und Ordnervergleich
- Kopieren und Verschieben, auch rekursiv
- Ordner anlegen, Löschen mit Warnung, Umbenennen
- DOS-Attribute ändern
- Dateiinfo mit DOS-Name, Größe, Datum, Attributen und GEOS-Benutzernotizen
- GEOS-Programme starten
- Textdateien im Texteditor öffnen, mit Prüfung auf Binärdateien
- eingebauter Text-/Hex-Viewer mit Blättern
- Benutzermenü über `[GeosCommander]` in der `GEOS.INI` (`prog1` bis `prog10`)
- Fenster tauschen und aktualisieren
- optionale Norton-Farben (tiefblau/hellcyan/weiß/gelb, Auswahl cyan mit schwarzer Schrift)
- Funktionsleiste und Tastenkürzel: F2 Info, Strg+F3 Anzeigen, F4 Edit, F5 Kopieren, F6 Verschieben, F7 Ordner, F8 Löschen, F9 Name, F11 Vollbild, Tab Fensterwechsel

## Getestet

Version 1.3.1 wurde in Basebox mit FreeGEOS geprüft, unter anderem:

- Norton-Farben an/aus und nach Neustart erhalten (deutsch 800×600, englisch 640×480), Auswahl schwarz auf cyan, Ordner weiß, Dateien hellcyan, Überschriften gelb; Farben an den GEOS-Farb-Indizes geprüft, Screenshots farbkorrigiert (Basebox vertauscht Rot/Blau)
- Ansichten links/rechts getrennt: Kurz, Voll, Breit, Status, Baumdiagramm, Quick View; Einstellungen bleiben nach Neustart erhalten
- Status mit dirinfo „GlobalPC 3.0“, fehlende dirinfo mit NC-Meldung, dirinfo neu angelegt und bearbeitet (Datei danach CP850 mit CR+LF geprüft)
- Quick View folgt der Auswahl im anderen Fenster, CP850-Umlaute korrekt; Baumdiagramm-Enter/Doppelklick wechselt in den Ordner
- F5 in Status-Ansicht wird mit Erklärung gesperrt, F5-Rückfrage „Nein“ kopiert nichts, F7-Cursor ohne Klick, Info deutsch/englisch Version 1.3.1 nur mit Nico-Logo (PackBits-Logo blau/weiß)
- Benutzermenü: Metronom aufgenommen (`prog1` in der GEOS.INI) und aus dem Menü gestartet
- EC-Fassung deutsch startet ohne KR-Fehler; Menüleiste passt deutsch und englisch bei 640×480
- Tiefer Pfad `C:\ENSEMBLE\PRTEST01\PRTEST02\PRTEST03\PRTEST04` mit dirinfo: Navigation, Status und Quick View ohne Fehler (1.3.1)
- Nicht hier beweisbar: Johannes' GlobalPC, seine konkrete GEOS.INI und lange Windows-Dateinamen auf seinem System

Version 1.2.4 wurde in Basebox mit FreeGEOS geprüft, unter anderem:

- 800×600 und 640×480, deutsche und englische Fassung, Vollbildstart und F11
- F5-/F6-Rückfrage: „Nein“ kopiert/verschiebt nichts, „Ja“ kopiert/verschiebt
- F6 bei gleichem Ordner öffnet Umbenennen; Enter bestätigt, beide Fenster zeigen danach den neuen Namen
- F7 mit Enter im Eingabefeld, F8 mit Rückfrage
- F7/F9: Dialog öffnen und ohne Mausklick sofort tippen, Enter bestätigt, ESC bricht ab (1.2.1)
- Anzeigen-Fenster ohne grauen Leerbereich unten: lange README.TXT und kurze Datei bei 800×600, Hex-Ansicht, lange Datei bei 640×480 und englische Fassung (1.2.1)
- Enter/Doppelklick: GEOS-Programm startet, GeoWrite-Dokument öffnet GeoWrite mit dem Dokument, `TXT`/`BAT` im großen Anzeigen-Fenster
- Verknüpfungen: `*.GIF` öffnet den Graphics Viewer, ein eigener `filenameTokens`-Eintrag öffnet den Texteditor, ein `dosAssociations`-Eintrag fragt vor dem DOS-Start zurück; der bestätigte DOS-Start lief in Basebox bis zur DOS-Meldung „Press ENTER to return to PC/GEOS“
- versteckte Dateien aus/ein einschließlich `@Directory Information`, Zustand in der `GEOS.INI`
- Info aus dem Datei-Menü nur mit Nicos Logo, bei 640×480 vollständig sichtbar und deutlich niedriger, ESC schließt; alle Menüs auf doppelte Punkte geprüft
- Info-Fenster deutsch und englisch nur mit blau/weißem Nico-Logo, ohne JME-Logo (1.2.3), Version 1.2.4
- Nicos PR Nr. 1 unverändert in einer Kopie geprüft: Schreibschutz wirkt, feste Pfadbreite 46 schnitt das Pfadende ab, 80-%-Viewer ließ die Hex-Ansicht bei 640×480 umbrechen; angepasst übernommen und danach deutsch/englisch erneut geprüft: langer Pfad bei 800×600 und 640×480, Viewer lang/kurz/Hex, Schreibschutz, F7-Fokus, Info, F5-Rückfrage „Nein“ (1.2.4); Achtung: Die Basebox-Screenshot-Aufnahme vertauscht Rot und Blau, die Bilder im Ordner `bilder` sind deshalb farbkorrigiert abgelegt
- EC-Fassungen deutsch und englisch gestartet
- Ansicht in allen drei Modi mit echten langen Windows-Dateinamen im Testordner („Langer Windows Dateiname.txt“): GEOS-Langname, DOS-Kurzname `LANGER~1.TXT` und Windows-Langname; Umschalten per Menü und per Tastatur (Alt+i, dann d/w/p), Modus bleibt nach Neustart erhalten (`namemode` in der `GEOS.INI`)
- Dateioperationen in den Ansichten: Kopieren mit Rückfrage, Umbenennen-Dialog zeigt den DOS-Namen und unverändertes Bestätigen erhält den Langnamen, F7 mit Enter, F8 mit Rückfrage, versteckte Dateien ein/aus, Info nur mit Nicos Logo und ESC
- alle Menüs deutsch und englisch mit Unterstrichen fotografiert; Hotkeys per Tastatur geprüft (Alt+d/k kopiert, Alt+i/d/w/p schaltet die Ansicht, Alt+o/s versteckte Dateien, Alt+d/i Info); deutsche Umlaute in Menüs, Dialogen, Status und Info („Öffnen“, „Löschen“, „Größe“, „Einträge“, „gewählt“, „für“, „Möller“)

Alle vier Fassungen (DE/EN, normal/EC) bauen ohne Compilerwarnungen und Fehler; der Linker meldet nur die schon bei 1.1 bekannten Segmentgrößen-Hinweise. Im Basebox-Testordner legte das Kopieren einer Datei mit langem Windows-Namen die Zieldatei zwar an, meldete aber einen Fehler (Verhalten des Testlaufwerks/Treibers, in allen drei Ansichten gleich); auf einer echten DOS-Partition mit LFN muss Johannes das auf seinem System gegenprüfen. Was Basebox außerdem nicht beweisen kann: das Verhalten auf Johannes' GlobalPC-System, das DOS-Hidden-Attribut auf einer echten DOS-Partition und Verknüpfungen seiner konkreten `GEOS.INI`.

## Quellcode bauen

Deutsche Fassung: `VCGeos/` als `Local/Appl/VCGeos` in den FreeGEOS-/PC-GEOS-Quellbaum legen und dort bauen:

```sh
mkmf
pmake depend
pmake vcgeos.geo
pmake
```

`pmake` ohne Ziel baut zusätzlich die EC-Fassung `vcgeosec.geo`.

Englische Fassung: `VCGeosEN/` als `Local/Appl/VCGeosEN` ablegen, zusätzlich `vcgeos.goc` und `vcnicologo.goh` aus `VCGeos/` dorthin kopieren und bauen:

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

Nico Schu erlaubt die Öffentlichmachung und die Weiterentwicklung und hat die MIT-Lizenz gewählt; siehe `LICENSE` und `LIZENZ.TXT`.

Die im Programm eingetragene Hilfedatei `vcgeos` mit Kontext `TOC` lag dem Ausgangspaket nicht bei; seit 1.4.2 liegt Nicos deutsche Hilfe als `fertig/VCGEOS.000` bei (Quelle `VCGeos/Hilfequelle/VCGEOS.000`, in 1.4.3 per Pull Request Nr. 6 aktualisiert; seit 1. Januar 2027 aus `hilfe/vcgeos.txt` gebaut) und gehört nach `USERDATA\HELP`. `HILFE.TXT` und `HELP.TXT` bleiben die früheren Textvorschläge.
