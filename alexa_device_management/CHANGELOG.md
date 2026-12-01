# Changelog

## 3.16.2

- Aktive Gesamtgeräte haben Vorrang. Einzelne Alexa-Endpunkte zeigen nur noch Funktionen außerhalb eines Gesamtgeräts. Explizit hinterlegte Home-Assistant-Aliase zählen zur selben Funktion.

## 3.16.1

- In der mobilen Hochkantansicht bleiben die Aktionen zum Speichern und Übernehmen am unteren Rand der Gruppierungsdialoge sichtbar. Wischgesten scrollen die Vorschau und die Entitätsliste im Dialog.
- Ein Dunstabzug lässt sich als gemeinsames Alexa-Gerät mit Lüfterstufen und separat schaltbarem Haubenlicht speichern. Der Gruppierungsdialog kann bisherige Funktionen aus bereits exportierten Einzelgeräten übernehmen.

## 3.16.0

- Lüfter und Dunstabzüge können als „Lüfter“ mit Ein/Aus und den von Home Assistant gemeldeten Geschwindigkeitsstufen an Alexa exportiert werden.

## 3.15.0

- Die Geräteübersicht lädt zunächst nur einen kompakten Suchindex. Vollständige Geräte- und Entitätsdaten werden beim Öffnen eines Bereichs in Paketen zu höchstens 25 Geräten nachgeladen.
- Der zentrale Bearbeitungsmodus öffnet nur bereits aufgeklappte Bereiche. Große Entitätslisten einzelner Geräte, Alexa-Geräte ohne Zuordnung und die Entity-Auswahl für virtuelle Gruppen werden schrittweise angezeigt, damit große Bestände den Browser nicht blockieren.
- Suchfilter und Entwürfe bleiben bereichsübergreifend nutzbar; beim Nachladen wird nur der betroffene Bereich aktualisiert.
- Hintergrundabrufe zeigen bei geladenen Geräten keine laufenden Statusmeldungen mehr. Meldungen zu manuellen Aktionen und Fehlern überlagern die Seite und verschieben die Geräteliste nicht.
- Beim Hochscrollen erscheint die Suche direkt unter dem Kopf. Beim Herunterscrollen gibt sie den Platz wieder frei.

## 3.14.0

- Der Alexa-Geräteabgleich startet nur noch manuell. Gespeicherte Änderungen werden beim zentralen Abgleich gezielt gesendet; einzelne aktive Geräte können separat aktualisiert werden. Der Bestandsabruf bleibt asynchron.
- Die Geräteübersicht indexiert Alexa-Kennungen einmal pro Bestandsabruf und lädt auch nach „Aktualisieren“ sofort aus dem Cache. Der Bearbeitungsmodus wartet nicht mehr auf einen laufenden manuellen Abgleich.
- Das Standardprofil aktiviert den zweiten Taster eindeutig erkannter Fibaro FGD-212 Dimmer nicht als eigene Alexa-Lampe.
- Ein gespeicherter Abgleichstand verhindert wiederholte Meldungen unveränderter Endpunkte. Fehler zeigen verfügbare Alexa-HTTP-Statuscodes; alte Stände ohne Einzelprüfsummen können beim ersten Abgleich einen vollständigen Bericht benötigen.

## 3.13.0

- „Bearbeiten“, Speichern und Verwerfen bleiben gemeinsam im Sticky-Kopf erreichbar, auch auf dem Handy. Alexa-Namen, verständlich benannte Gerätetypen und Zugriff stehen direkt an jeder Entity.
- Entities lassen sich direkt in der Liste zum Zusammenfassen auswählen. Erst bei einer Auswahl erscheint die Aktion „Als ein Alexa-Gerät“ mit vorausgefüllten Namen und Funktionen. Ein separater Anlegen-Button entfällt; zusätzliche Funktionen lassen sich gezielt ergänzen.
- Neue Gruppen werden nicht länger fälschlich als bereits zur Auflösung vorgemerkt abgewiesen. Der gemeinsame Alexa-Name erscheint pro Gerät nur einmal; Funktionsnamen bleiben einzeln änderbar.
- Die Oberfläche verwendet automatisch aus dem Dateiinhalt abgeleitete Asset-Kennungen. Das verhindert, dass nach einem App-Update weiterhin die alten JavaScript-/CSS-Dateien unter der bisherigen Kennung 3.11.2 geladen werden.

## 3.12.0

- Die zentrale Bearbeitung erlaubt auch bei gruppierten Geräten das Ändern des Alexa-Gesamtnamens und der einzelnen Funktionsnamen. Jede Entity erhält einen aus Home Assistant vorgeschlagenen, überschreibbaren Alexa-Typ (z. B. Schalter als Licht) und die Auswahl „Nur lesend“ / „Kann gesetzt werden“. Reine Sensoren bleiben lesend; Lesezugriff wird bei Alexa-Steuerbefehlen durchgesetzt. Individuelle Typen und Zugriffsrechte bleiben innerhalb einer Gruppe erhalten.

## 3.11.4

- Gleichzeitige Alexa-Statusabfragen teilen sich einen begrenzten Home-Assistant-Verbindungspool. Die native YAML-Konfiguration wird außerhalb der Ereignisschleife geladen und bis zur nächsten Dateiänderung wiederverwendet. Das verhindert wiederholtes blockierendes Parsen bei großen Abfragewellen; Benutzerautorisierung und Konfigurationsänderungen bleiben wirksam. Verbindungsfehler und Zeitüberschreitungen liefern gezielte Gateway-Fehlerantworten.

## 3.11.3

- Alexa-Statusabfragen laden Entities in virtuellen Gesamtgeräten parallel. Eine fehlende oder vorübergehend nicht verfügbare Entity lässt die übrigen erreichbaren Zustände weiter melden; nur wenn keine Statusfunktion lesbar ist, gilt das Gesamtgerät als nicht erreichbar. Fehlende Thermostat-Isttemperaturen verbergen Sollwert und Modus nicht mehr.

## 3.11.2

- Die zentrale Bearbeitungsleiste steht direkt über der gesamten Geräteauflistung. Sie erscheint genau einmal für alle Bereiche; Bereichszeilen dienen nur zum Auf- und Zuklappen.

## 3.11.1

- Der zentrale Button „Bearbeiten“ klappt beim Start alle aktuell sichtbaren Geräte und ihre Entity-Listen auf. Es ist kein Öffnen jeder einzelnen Liste mehr nötig, um die Auswahl zu bearbeiten.
- Der zentrale Modus blendet pro Gerät die überflüssigen „Entitäten schließen“-Buttons aus. Beim Fortsetzen eines gespeicherten Entwurfs bleibt der vorherige Öffnungszustand erhalten.
- Die Alexa-Gruppenliste nennt den Einstieg „Gruppe öffnen“ statt eines weiteren „Bearbeiten“-Buttons; alle Änderungen bleiben Teil des zentralen Entwurfs.

## 3.11.0

- Virtuelle Alexa-Gesamtgeräte können in der GUI aus Entities verschiedener Home-Assistant-Geräte zusammengestellt werden. Die Gruppen erscheinen in einer Vorschau und werden als Teil des zentralen Entwurfs erst mit „Fertig – alles speichern“ übernommen.
- Lesbare numerische Entities ohne fertiges Standardprofil können als Alexa-RangeController mit Einheit, Funktionskennung, Wertebereich und Präzision aufgenommen werden. Prozent und Liter werden vorgeschlagen; die Werte bleiben nur lesbar.
- Virtuelle Gruppen lassen sich im Bearbeitungsmodus umbenennen, erweitern, ändern oder auflösen. Beim Auflösen bleiben ihre bisherigen Entities als einzelne Endpunkte exportiert.

## 3.10.0

- Die Geräteübersicht hat jetzt einen zentralen Bearbeitungsmodus. Entity-Auswahl und Namen werden als Entwurf gesichert und erst mit „Fertig – alles speichern“ gemeinsam übernommen; der regelmäßige Alexa-Abgleich pausiert währenddessen.
- Ein offener Entwurf stellt nach einem Seitenneuladen Auswahl, Namen, Filter, Scrollposition und geöffnete Gerätelisten wieder her. Der Abgleich wird beim Fortsetzen erneut pausiert; ein Entwurf kann ausdrücklich verworfen werden.
- Die wiederholten Aktivieren-/Deaktivieren- und Speichern-Schaltflächen pro Gerätezeile entfallen. Standardprofile für sichtbare Geräte lassen sich im Bearbeitungsmodus vormerken und werden gemeinsam beim Abschluss gespeichert.

## 3.9.0

- Der Standard fasst die unterstützten Funktionen eines Home-Assistant-Geräts automatisch zu einer Alexa-Gerätevorschau zusammen. Mehrere Relaisausgänge werden mit eigenen Funktionsnamen als getrennte Schalter im gemeinsamen Alexa-Gerät angelegt; die Gruppierungsansicht kann sie bei Bedarf auf einzelne Alexa-Geräte verteilen.
- Beim ausdrücklich gestarteten Alexa-Abgleich werden bereits aktivierte, noch nicht gruppierte v6-Entities desselben HA-Geräts nach dem Standard zusammengeführt. Explizite Einzelgeräte-/Funktionsprofile bleiben erhalten; deaktivierte Entities werden nicht aktiviert. Temperatur- und klar benannte Sollwert-Helfer am selben aktiven Thermostat werden als bereits im Thermostat enthaltener Wert entfernt.
- Geräteübersicht und Gruppierungsdialog zeigen vor dem Speichern Alexa-Gerätenamen, Anzahl und Funktionen. Vorschau, Eingaben und Aktionen sind auf schmalen Mobilbildschirmen lesbar.
- Unveränderte Autosaves senden keinen Alexa-Report. Der Hintergrundlauf prüft regelmäßig nur den lokalen Änderungsstand und wiederholt Fehler; ein bereits akzeptierter, aber noch nicht im Alexa-Bestand sichtbarer Endpunkt wird nicht alle zehn Minuten erneut gesendet.

## 3.8.1

- Die Gruppierungsansicht lädt gespeicherten Modus und Alexa-Gesamtnamen wieder korrekt. Für ein Thermostat mit zusätzlichen Temperatur-Sensor-Entities schlägt sie standardmäßig nur das `climate`-Entity mit Ist- und Sollwert vor; der separate Export bleibt wählbar.
- Eine ausdrücklich gewählte Einzelgeräte-Exportform bleibt gespeichert und wird beim nächsten Öffnen nicht wieder auf den Thermostat-Standard zurückgesetzt.

## 3.8.0

- Neue Alexa-Exporte erhalten standardmäßig ein domainbasiertes Funktionsprofil: Dimmbare Lichter bekommen Ein/Aus und Helligkeit, Rollläden nur die Position, Thermostate Modus, Sollwert und Ist-Temperatur. Das Gruppenfenster kann ausdrücklich auf eigene Funktionen umgestellt werden.
- Relaisnamen und Geräteklasse schlagen die Alexa-Kategorie Licht, Steckdose oder Schalter vor. Ein Heizventil bleibt ein Ein/Aus-Schalter; ein echtes Thermostat braucht weiterhin eine `climate`-Entität.
- Alexa-Thermostatstatus enthält jetzt, wenn Home Assistant ihn liefert, auch die gemessene Raumtemperatur.
- Nutzerdefinierte Controller und optionale Stoppfunktion für Rollläden werden in der v6-Konfiguration gespeichert; ungewählte Optionen bleiben deaktiviert.

## 3.7.0

- Die geöffnete Entitätenauswahl bleibt bei Bestandsaktualisierungen geöffnet. Im Lesemodus sind Auswahlfelder und Aktionen geschützt; „Bearbeiten“ pausiert den regelmäßigen Alexa-Abgleich, wartet den laufenden Durchlauf ab und gibt dann die Eingaben frei. „Fertig“ speichert und gibt den Abgleich wieder frei.
- Die Zähler in der Geräteübersicht sind anklickbare Filter. Treffer werden einschließlich ausgeblendeter Einträge aufgeklappt; Duplikate haben einen eigenen Filter.
- Bei bereits ausgewählten, dimmbaren Home-Assistant-Lichtern ergänzt der Export fehlende `Alexa.BrightnessController`-Funktionen anhand der unterstützten Farbmodi. Ein-/Aus-Lichter erhalten keine Dimmfunktion.

## 3.6.3

- Der Alexa-Sync wartet vor dem Abgleich auf ausstehende Namensänderungen, damit kein alter Name aus der gespeicherten Konfiguration zurückkommt.

## 3.6.2

- Alexa-Namen in der Geräteübersicht lassen sich jetzt ausdrücklich speichern und werden zusätzlich beim Verlassen des Feldes übernommen. Die Oberfläche bestätigt den gespeicherten Wert.
- Wartende Autosaves erfassen die Konfiguration erst nach vorherigen Schreibvorgängen und verwenden damit die aktuelle v6-Revision; schnelle Namensänderungen laufen nicht mehr mit einer veralteten Revision in einen Konflikt.

## 3.6.1

- Der Alexa-Abgleich fragt jetzt auch `legacyAppliance.applianceId` ab und liest daraus die native `native:ha:<entity_id>`-Kennung. Amazons `legacyAppliance.entityId` ist bei diesen Skill-Geräten nur eine UUID; dadurch wurden ausgewählte Home-Assistant-Entitäten trotz vorhandenem Alexa-Endpunkt als ausstehend gezählt.

## 3.6.0

- Home-Assistant-Geräte lassen sich in der Geräteübersicht als benanntes Alexa-Gesamtgerät mit mehreren Funktionen oder als mehrere einzelne Alexa-Geräte konfigurieren. Pro Funktion sind Name und Exportauswahl einstellbar; abgewählte Entitäten werden aus dem v6-Export entfernt und der Alexa-Abgleich startet automatisch.
- Mehrere Relais werden in einem Gesamtgerät als getrennte Alexa-ToggleController mit stabilen Instanzen angeboten. Beim Wechsel zurück zu einzelnen Geräten werden sie wieder zu eigenständigen PowerControllern.

## 3.5.3

- Fragt Amazons `legacyAppliance.entityId` gezielt im Gerätebestand ab. Diese stabile Herstellerkennung fehlte im bisherigen Überblick, obwohl sie in den Gerätedetails vorhanden ist; v6-Zuordnungen werden damit auch dann erkannt, wenn Amazons interne UUID nicht mit der nativen Endpunkt-ID übereinstimmt.

## 3.5.2

- Verknüpft aktive Alexa-Geräte mit opaken Amazon-IDs über die exakte GraphQL-`endpointId`. Dadurch stimmen v6-Zähler und Gerätezuordnung; nach Abwahl kann der Lifecycle-Abgleich dieselbe native ID gezielt aus Alexa entfernen. Hersteller- oder Namensähnlichkeit allein wird nicht als Gerätezuordnung verwendet.
- Eine gespeicherte Aktivierung/Abwahl startet den Alexa-Abgleich sofort im Hintergrund; laufende Abgleiche werden nach einer gleichzeitigen Änderung erneut ausgeführt.


## 3.5.1

- Fehlende Alexa-Erreichbarkeitsdaten werden als „unbekannt“ statt als „nicht erreichbar“ angezeigt; nur ausdrücklich als offline gemeldete Duplikate kommen für die automatische Bereinigung infrage.
- Die Geräteübersicht meldet eine fehlende v6-Konfiguration als API-/Versionskonflikt, statt mit einem JavaScript-Fehler auf leere Zähler zu fallen.

## 3.5.0

- „Weitere Infos“ fragt die aktuelle Alexa-Geräteregistrierung beim Öffnen erneut ab. Für den ausgewählten Eintrag werden `connectedVia`, Anbieterbeschreibung, Hersteller, Modell, Typen, Aliase und unterstützte Fähigkeiten angezeigt; der letzte Bestandsabruf bleibt separat gekennzeichnet.
- Wenn Alexa keine Zuordnung liefert oder die Live-Abfrage fehlschlägt, wird das ausdrücklich angezeigt statt alte Snapshot-Daten als aktuelle Alexa-Details auszugeben.

## 3.4.0

- Unerwartete Fehler bei Webanfragen protokollieren Route, interne Client-IP und Traceback; Query-Parameter, Header und Request-Inhalte bleiben außen vor, häufige Zugangsdaten im Fehlertext werden redigiert.
- Alexa-Gerätekacheln bieten „Weitere Infos“ mit den Rohdaten des letzten Alexa-Bestandsabrufs, dessen Zeitpunkt und betroffenen Fehlerquellen. Zugangsdatenfelder werden ausgeblendet.

## 3.3.2

- Debug-Antworten werden in schreibgeschützten Textfeldern angezeigt, damit sie auch in iOS-WebViews per langem Tippen markiert und kopiert werden können.

## 3.3.1

- Die Debug-Ausgabe lässt sich auf Mobilgeräten in eine Vollbildansicht vergrößern. JSON kann per langem Tippen markiert oder über eine iOS-kompatible Kopierfunktion übernommen werden.

## 3.3.0

- In der Alexa-Geräteliste können mehrere verwaiste oder nicht zugeordnete Geräte markiert und gemeinsam gelöscht werden. Der Löschauftrag zeigt den Fortschritt; fehlgeschlagene Geräte bleiben markiert.
- Bestätigte alte Home-Assistant-v5-Geräte senden im Hintergrund jetzt zuerst den offiziellen DeleteReport. Die App meldet sie erst nach einem vollständigen, frischen Alexa-Bestand als entfernt; angenommene, aber noch sichtbare Einträge bleiben zur Wiederholung vorgemerkt.
- Die Debug-Seite zeigt getrennte Status-Endpunkte für v5-Deployment/DeleteReport und v6-Veröffentlichung/Bereinigung. Der experimentelle GET-Delete-Probe wurde schreibgeschützt, destruktive Aufrufe liefern HTTP 410.

## 3.2.0

- Die Geräteübersicht verwendet einen persistenten HA- und Alexa-Gruppen-Cache. Sie zeigt vorhandene Daten sofort und aktualisiert veraltete Bestände im Hintergrund.
- Beim ersten Start ohne Cache erscheint die Oberfläche sofort mit einem Ladehinweis und aktualisiert sich automatisch, sobald die Hintergrundabfrage fertig ist. „Aktualisieren“ bleibt ein erzwungener Live-Abruf.

## 3.1.1

- Die Bereinigung alter Alexa-v3-Endpunkte verwendet ausschließlich `forgetEndpoint` mit der tatsächlich aus Alexa gelesenen Endpunkt-ID. Unpassende Mutationen wie `deregisterEndpoint` und `deleteDeviceGroup` werden nicht mehr mit geratenen IDs aufgerufen.
- Wenn Alexa einen Eintrag in der alten Geräteliste zeigt, ihn aber nicht in der Endpunktregistrierung findet, erklärt die Fehlermeldung, dass die Quell-Skill-Konfiguration beziehungsweise ein `DeleteReport` geprüft werden muss. Zugangsdaten werden dadurch nicht verändert.

## 3.1.0

- „Abgleichsdienst installieren“ entfällt in der Hauptansicht. Die beschriebene Option „Alexa-Abgleich aktivieren“ richtet den Dienst beim Speichern der Einstellungen ein und zeigt einen nötigen HA-Neustart an.
- Wiederholtes Speichern schreibt eine unveränderte, bereits geladene Einrichtung nicht erneut. Fehler der HA-Konfigurationsprüfung bleiben sichtbar; bei fehlgeschlagener Einrichtung wird die vorherige YAML wiederhergestellt. Die Einrichtung startet weder HA neu noch eine zusätzliche Alexa-Synchronisation.

## 3.0.3

- Der automatische Abgleich entfernt auch abgewählte native Geräte ohne bisherigen Veröffentlichungsverlauf sowie alte v5-Duplikate. Nur aktuell ausgewählte Endpunkt-IDs bleiben erhalten; fremde Anbieter und Echos werden nicht anhand ihres Namens gelöscht.
- v5-Erkennung berücksichtigt normalisierte und verschachtelte Anbieterfelder. Fehlende/ungültige Auswahl blockiert Löschungen; erneute Auswahl wird direkt vor jeder Löschung geprüft und tatsächliche Entfernung mit frischem Alexa-Bestand bestätigt. UI zeigt verbliebene unerwünschte Geräte und fehlgeschlagene Bereinigung.

## 3.0.2

- Die 15 AWS-Testereignisse liegen als einzelne vollständige JSON-Dateien vor und werden weiterhin von der Offline-Testsuite geprüft.
- Lokales Hilfsskript setzt den HA-OAuth-Token zentral aus einer Umgebungsvariable ein und ersetzt auf Wunsch Endpunkt-IDs in allen passenden Tests. Private Ausgabedateien, explizite Neugenerierung nach Tokenwechsel und Tests für Fehlerfälle; keine Änderung der produktiven Authentifizierung und keine Geräteaktionen.

## 3.0.1

- Gemeinsame Offline-Tests für Lambda und Gateway prüfen Discovery, Gerätesteuerung und Status-Readback für Lampen, Steckdosen, Rollläden, Thermostate und Sensoren einschließlich Zisterne mit Litern/Prozent.
- Tests prüfen OAuth/Gateway-Authentifizierung, v5-Sperre, Fehlerzustände, EndpointHealth und die Übereinstimmung angekündigter und gelieferter Eigenschaften. 15 AWS-Testereignisse mit Platzhaltern und eine Anleitung ergänzen die automatischen Tests; keine echten Geräte werden in der Testsuite geschaltet.

## 3.0.0

- v6 ist die Hauptkonfiguration: Auswahl und Alexa-Namen bearbeiten die native YAML; v5-JSON bleibt als Archiv erhalten und wird nie mehr exportiert. Die Migrationsseite entfällt.
- Native Discovery ist unabhängig vom alten v5-Pfad. AddOrUpdateReport veröffentlicht dieselben v6-Endpunkte wie die Lambda, in größenbegrenzten Batches; fehlgeschlagene Veröffentlichungen werden erneut versucht.
- Erkannte HA-v5-Geräte werden automatisch und unabhängig von der früheren Auswahl entfernt. Native Endpunkte, Echos und fremde Anbieter bleiben geschützt; frischer Alexa-Bestand bestätigt Löschungen.
- Zähler zählen logische v6-Endpunkte, einschließlich mehrerer Messwerte pro Gerät. Der v6-Editor schützt vor parallelem Überschreiben und der 300-Endpunkt-Grenze.
- Upgrade erfordert die neue AWS-Lambda und den aktualisierten HA-Abgleichsdienst (HA-Neustart). Keine automatische Skill-Neuverknüpfung und keine automatische Freigabe archivierter Geräte.

## 2.24.0

- Auswahl strikt begrenzt, auch bei leerer Liste; Abgleich entfernt eindeutig identifizierte, nicht ausgewählte HA-Altgeräte und bewahrt aktive native v6-Geräte.
- Ausstehende Löschungen bleiben über erneutes Ausrollen erhalten; UI erklärt Anwendung und zeigt Bereinigungsfehler.
- Mobile Modulansicht ohne zusätzliche schmale Grid-Spalte und übergroßen fixierten Kopf.
- Abschließbare v5-Migration: alle v5-Freigaben deaktivieren, zugehörige Alexa-Endpunkte bereinigen und zukünftige Freigaben auf v6 begrenzen.

## 2.23.1

- Kompaktere Entitätslisten in der mobilen Ansicht; v6-Migrationstabelle als schmale Gerätekarten statt horizontaler Tabelle.

## 2.23.0

- Native v6-Massenmigration mit Mehrfachauswahl, gestaffelter Aktivierung und Rollback (max. 50 Geräte je Transaktion).
- Zusätzliche native Controller für Thermostate, Kontakt-, Bewegungs- und Temperatursensoren; nicht eindeutig klassifizierte Sensoren bleiben ausgeschlossen.

## 2.22.0

- Migrationsoberfläche zeigt den globalen v6-Status deutlich, erklärt nicht automatisch migrierbare Geräte und nennt blockierende Voraussetzungen direkt am Gerät.
- Import und Einzelaktivierung schützen bestehende native YAML-Änderungen vor parallelem Überschreiben; UI, Status und Editor bleiben nach jeder Aktion synchron.

## 2.21.0

- v6-Migrationsoberfläche: globale native Aktivierung, editierbare YAML-Konfiguration mit Validierung, sicherer Speicherung und Konflikterkennung; Einzelgeräte-Migration bleibt explizit.

## 2.20.1

- Gruppenabruf akzeptiert HTTP 299 mit gültigen Phoenix-JSON-Daten; Fehler zeigen keine privaten Antwortinhalte.
- Geräteübersicht ordnet aktive native v6-Endpunkte allen gebundenen HA-Entitäten zu, getrennt vom v5-Export. „In Alexa zugeordnet“ bestätigt ausdrücklich keine funktionierende Statusübertragung.
- Lambda verarbeitet AcceptGrant mit `payload.grantee.token`; v5-Capabilities und Statusantworten bleiben konsistent mit den direkt von Home Assistant gesendeten Ereignissen.
- Native Discovery, ReportState und Steuerantworten enthalten EndpointHealth und alle abrufbaren Eigenschaften; nicht verfügbare Zustände werden nicht als „aus“ gemeldet, HA-Messzeitpunkte bleiben erhalten und Authentifizierungsfehler werden korrekt weitergegeben.
- JSON-Schemas akzeptieren bereits unterstützte native Rollladenposition und Stopp; Regressionstests für Gruppen, Zuordnung, OAuth und Protokollkonsistenz.
- Die Lambda-Korrekturen benötigen eine separate Aktualisierung in AWS. Keine automatische Änderung bestehender Geräte, Skill-Verknüpfungen oder Konfigurationen.

## 2.20.0

- Neue UI „v5 → v6 Migration“ mit Vorschau, deaktiviertem Import sowie Aktivierung und Rollback einzelner Geräte; v5-Export bleibt unverändert.

## 2.19.0

- Native v6-Rollläden: Positionsabfrage, absolute und relative Positionssteuerung sowie Stopp; deaktivierte Migrationsentwürfe für v5-Cover.

## 2.18.0

- Stufenweise v5→v6-Migration: Vorschau und deaktivierte Geräteentwürfe ohne Änderung des v5-Exports; bei gezielter Aktivierung keine doppelte Discovery, jederzeit rückgängig.

## 2.17.2

- v5-Rollläden ohne überflüssigen Ein-/Ausschalter; echte Kontaktsensoren bleiben erhalten, falsche Kontakt-Capabilities an Schaltern werden ausgeblendet. Statusantworten entsprechend angepasst.

## 2.17.1

- Fix: Alexa-OAuth-Benutzertoken werden direkt über Home Assistant Core statt über den Supervisor-Proxy authentifiziert; Regressionstests für v5/v6.

## 2.17.0

- Eigenes Alexa-Lambda mit paralleler v5-Weiterleitung und v6-Discovery aus HA-YAML; sichere Gateway-API für Status und Steuerung.

- Separate native-skill configuration under `/config/alexa_device_management/native/config.yaml`, disabled by default; legacy JSON/YAML export remains independent.

- GitHub Actions auf Node.js-24-kompatible Checkout- und Python-Setup-Versionen aktualisiert.

- Neues geräteorientiertes Metadatenmodell (Schema v6) mit mehreren Alexa-Capabilities pro Endpunkt.
- Rückwärtskompatible Migration bestehender Entity-Konfigurationen, JSON Schema, Tests und KI-Agentendokumentation.
- Bestehender Home-Assistant-Alexa-Export bleibt vorerst unverändert.

## 2.16.16

- **Geräteübersicht**: Home-Assistant-Registrierungen dürfen über WebSocket bis zu 16 MiB groß sein. Dadurch können Installationen mit vielen Entitäten die Übersicht wieder laden, wenn die Antwort das bisherige 4-MiB-Standardlimit überschreitet.
- **Regressionstest**: Eine Antwort mit 4.284.956 Byte wird vollständig gelesen; Nachrichten oberhalb des neuen Limits werden weiterhin abgewiesen.

## 2.16.15

- **Fix 403**: Die Home-Assistant-Konfigurationsprüfung verwendet nicht mehr den für Apps mit Standardrolle verbotenen Supervisor-Endpunkt `/core/check`, sondern den freigegebenen Core-REST-Endpunkt `/api/config/core/check_config`.
- **Berechtigungen**: Für die Prüfung ist keine zusätzliche Supervisor-Managerrolle nötig; die vorhandene, engere Freigabe `homeassistant_api: true` genügt.
- **Fehlerausgabe**: Das REST-Ergebnis `valid` beziehungsweise konkrete Inhalte aus `errors` werden korrekt ausgewertet und angezeigt.

## 2.16.14

- **Fix Deployment**: Eine neu installierte oder aktualisierte Event-Gateway-Custom-Integration wird nicht mehr sofort in `alexa.yaml` referenziert. Die App fordert zunächst den notwendigen Home-Assistant-Neustart an und setzt das Deployment danach fort.
- **Fehlerdiagnose**: Die vollständige Meldung der Home-Assistant-Konfigurationsprüfung wird in der Geräteoberfläche angezeigt, statt nur den allgemeinen Rollback-Hinweis auszugeben.
- **Sicherheit**: Beim erforderlichen Event-Gateway-Bootstrap bleibt die bestehende `alexa.yaml` unverändert; erst nach geladenem Custom Component wird geschrieben und geprüft.

## 2.16.13

- **Fix Export**: Ältere Autosave-Antworten ersetzen nicht mehr das gesamte aktuelle Browsermodell und können dadurch keine zwischenzeitlich geänderten Checkboxen oder Alexa-Namen mehr zurücksetzen.
- **Verifikation**: Nach dem Schreiben werden die Entity-Auswahl und alle vergebenen Alexa-Namen direkt aus der tatsächlichen `alexa.yaml` zurückgelesen und mit der gesendeten Konfiguration verglichen.
- **Rückmeldung**: Ein erfolgreiches Deployment zeigt nun ausdrücklich die geprüfte Anzahl und den geschriebenen Dateipfad an; Abweichungen werden als Fehler gemeldet statt scheinbar erfolgreich zu bleiben.

## 2.16.12

- **Bedienung**: „Event Gateway synchronisieren“ heißt jetzt verständlicher „Änderungen an Alexa senden“.
- **Tooltips**: Alle statischen und dynamischen Schaltflächen erklären ihre Wirkung beim Darüberfahren oder per Tastaturfokus in einem einheitlichen, gut lesbaren Tooltip.
- **Event Gateway**: Der Tooltip grenzt den offiziellen Add-/Update-/Delete-Abgleich ausdrücklich vom Schreiben der `alexa.yaml` und vom Home-Assistant-Neustart ab.

## 2.16.11

- **Fix Export**: Der Home-Assistant-Konfigurationsordner wird über den aktuellen App-Mount `homeassistant_config` schreibbar und explizit unter `/config` eingebunden. Dadurch schreibt das Deployment wieder in die tatsächliche Datei `/config/packages/alexa.yaml` statt in einen veralteten beziehungsweise falschen Containerpfad.

## 2.16.10

- **Export**: Mehrere Entitäten desselben Home-Assistant-Geräts können gleichzeitig für Alexa aktiviert und in die YAML-Konfiguration exportiert werden.
- **Alexa-Name**: Das Feld „Name bei Alexa“ ist pro Entität zuverlässig frei editierbar; ein Namensvorschlag kann optional übernommen werden.
- **Bedienung**: Beim Aktivieren einer Entität wird der vorgeschlagene Alexa-Name sofort sichtbar in das Eingabefeld übernommen.

## 2.16.9

- **Alexa-Name**: In der stabilen manuellen Entitätsauswahl kann für jede Entität wieder ein eigener Alexa-Name eingegeben werden. Änderungen werden automatisch gespeichert und beim Ausrollen als `entity_config.<entity_id>.name` geschrieben.
- **Kompatibilität**: Aliasnamen werden nicht als wirkungsloses Feld angeboten, da Home Assistants Alexa-Smart-Home-Schema pro Entität nur einen Namen unterstützt.

## 2.16.8

- **Fix**: Die tatsächliche Ursache der UI-Blockade wurde behoben: Der Observer für die Beschriftung von „Gerät exportieren“ änderte den Button bei jeder selbst ausgelösten DOM-Mutation erneut und erzeugte dadurch eine Endlosschleife.
- **Tests**: Ein Regressionstest stellt sicher, dass Text und Tooltip nur noch geändert werden, wenn ihr Wert tatsächlich abweicht.

## 2.16.7

- **Export**: Die stabile Geräte-Minimalansicht bietet wieder „Gerät exportieren“, „Export deaktivieren“ und eine manuelle Entitätsauswahl per Checkbox.
- **Stabilität**: Exportänderungen werden direkt gespeichert, ohne die vollständige Geräteübersicht neu zu laden oder den entfernten komplexen Kartenrenderer aufzurufen.

## 2.16.6

- **Stabilität**: Räume verwenden die bereits beim initialen Seitenaufbau berechneten Gerätelisten. Beim Aufklappen werden weder alle 2.312 Entitäten erneut gefiltert noch komplexe Gerätekarten aufgebaut.
- **Diagnosemodus**: Geöffnete Räume zeigen eine minimale Liste aus Gerätename und Entitätsanzahl. Damit wird der weiterhin blockierende Karten-/Steuerungspfad vollständig umgangen und die eigentliche Geräteliste bleibt nutzbar.

## 2.16.5

- **Fix**: Geräteköpfe eines geöffneten Raums werden ohne HTML-Templates ausschließlich über sichere DOM-Knoten und `textContent` erzeugt. Ungewöhnliche Gerätedaten können den HTML-Parser damit nicht mehr blockieren.
- **Kompatibilität**: Das in 2.16.4 ergänzte CSS-Containment wurde entfernt, da die Blockade auch bei nur einem Gerät auftrat und im Zusammenspiel mit dem dynamisch wachsenden Raumcontainer problematisch sein kann.

## 2.16.4

- **Fix**: Das Öffnen eines Raums führt keine synchrone DOM-Arbeit mehr im Klick-Handler aus. Geräte werden nach dem Klick in kleinen Gruppen über mehrere Browser-Frames eingefügt, sodass die Oberfläche bedienbar bleibt.
- **Performance**: CSS-Containment kapselt Layout und Darstellung der Räume sowie der Alexa-Karten. Änderungen in einem Raum lösen damit kein vollständiges Layout des langen Gesamtdokuments mehr aus.

## 2.16.3

- **Fix**: Das Auf- und Zuklappen eines Raums aktualisiert nur noch dessen eigenen Gerätecontainer. Der restliche DOM mit allen HA-Geräten, Entitäten und Alexa-Karten wird nicht mehr bei jedem Klick vollständig ersetzt.
- **Performance**: Raumaktionen behalten ihren Button im DOM und rendern weiterhin höchstens 25 Geräte je Schritt. Das verhindert die reproduzierbare Blockade des Browser-Hauptthreads beim Öffnen von „Küche“ und anderen Räumen.

## 2.16.2

- **Fix**: Beim Aufklappen eines Raums werden zunächst höchstens 25 Geräte gerendert. Weitere Geräte lassen sich kontrolliert in 25er-Schritten nachladen, damit große Räume den Home-Assistant-WebView nicht mehr durch einen einzigen synchronen DOM-Aufbau zum Absturz bringen.
- **Cache**: Die Versionskennung der Geräteübersicht wurde aktualisiert, damit Home Assistant die korrigierte JavaScript-Datei zuverlässig neu lädt.

## 2.16.1

- **Fix**: Die Verarbeitung großer oder sehr tief verschachtelter Phoenix-Antworten erfolgt jetzt iterativ und mit festen Grenzen. Dadurch kann die Raum-Anreicherung beim Laden der Geräteliste das Add-on nicht mehr durch rekursive beziehungsweise quadratische Verarbeitung zum Absturz bringen.
- **Tests**: Regressionstests decken eingebettete Phoenix-Daten, sehr tiefe Strukturen und die Abgrenzung tatsächlicher Gruppenmitglieder ab.

## 2.16.0

- **Geräteexport**: Ganze HA-Geräte lassen sich direkt über die Gerätezeile exportieren; automatisch wird eine geeignete Haupt-Entity gewählt.
- **Duplikatschutz**: Exportdaten werden um die HA-Geräte-ID ergänzt. Vorschau und Deployment verweigern in dieser Version mehrere aktive Alexa-Endpunkte für dasselbe physische Gerät; diese Einschränkung wurde mit 2.16.10 wieder aufgehoben.
- **Versionierung**: Entwicklungsstände verwenden keinen `rc`-Zusatz mehr.

## 2.15.1-rc1

- **Fix**: Versionsgebundene CSS- und JavaScript-URLs verhindern, dass Home-Assistant-Ingress nach einem Update die alte Geräteoberfläche aus dem Browsercache lädt.
- **Fix**: Der aufklappbare Gerätekopf verwendet das korrekte dreispaltige Layout für Pfeil, Gerätedaten und Aktionen.

## 2.15.0-rc1

- **Übersicht**: Bereiche und Geräte sind standardmäßig eingeklappt und können unabhängig aufgeklappt werden.
- **Performance**: Ausblenden und Einblenden aktualisiert die Ansicht sofort, ohne die vollständige Geräteliste neu zu laden.

## 2.14.1-rc1

- **Changelog**: Der vollständige Versionsverlauf bleibt dauerhaft in `CHANGELOG.md`; neue Versionseinträge werden oben ergänzt.

## 2.14.0-rc1

- **Geräteverwaltung**: Home-Assistant-Export und Alexa-Gerätebestand sind in einer gemeinsamen Ansicht zusammengeführt.
- **Status**: Vorhandene, ausstehende, doppelte und nur noch in Alexa vorhandene Endpunkte werden pro Entity angezeigt.
- **Ausblenden**: HA-Geräte, einzelne Entities und reine Alexa-Endpunkte können unabhängig vom Export verborgen werden.
- **Bedienung**: Export, Alexa-Gruppen, Umbenennen, Löschen, Deployment und Synchronisierung sind auf einer Seite verfügbar.

## 2.13.0-rc1

- **Event Gateway**: Neue, geänderte und entfernte Endpunkte werden offiziell per `AddOrUpdateReport` und `DeleteReport` an Alexa gemeldet.
- **Konfiguration**: Skill-Zugangsdaten werden ausschließlich über `!secret` referenziert.
- **Lifecycle**: Änderungen werden gegen den zuletzt tatsächlich ausgerollten Bestand berechnet.

## 2.11.26-rc1

- **Fix (Session „nicht verbunden" trotz erfolgreichem Login)**: Nach dem Login meldete die App „Alexa-Web-Session fehlt / Kein Amazon-Benutzer" (Geräte 0), obwohl der Login erfolgreich war und die Region `amazon.de` korrekt erkannt wurde. Ursache: `is_configured()` verlangt zwingend einen `csrf`-Wert in der gespeicherten Session. Die neuen curl_cffi-**Einweg**-Sessions verwarfen aber die `Set-Cookie`-Header der API-Antworten (inkl. `csrf`), die die frühere aiohttp-Version automatisch übernommen hatte — so blieb `csrf` leer und die Session galt als ungültig. Jetzt werden Response-Cookies aus curl_cffi zurück in den Cookie-Jar geschrieben (`store_response_cookies`). Falls `users/me`/`endpoints` kein `csrf` setzen, wird es zusätzlich über einen nicht-fatalen Priming-Aufruf (`/api/language`, `/api/ping`) geholt. Mit Regressionstest abgesichert.

## 2.11.25-rc1

- **Fix (TLS-Impersonation für die gesamte Geräte-API)**: 2.11.24-rc1 hat bestätigt, dass der Login mit iOS-TLS-Fingerabdruck (`curl_cffi`) durchläuft — „Alexa login successful, Session stored for eu-api-alexa.amazon.com". Da die **laufenden** App-Funktionen (Geräteliste, **Gruppen**, GraphQL/Nexus, Umbenennen, Löschen) dieselbe `alexa.amazon.com/api/*`-Schnittstelle nutzen, hätten sie ohne Impersonation denselben 401 bekommen. Alle sechs zentralen Alexa-API-Helfer in `server_clean.py` (`alexa_delete`, `alexa_raw_get`, `alexa_raw_delete`, `alexa_raw_post`, `alexa_raw_put`, `alexa_get_json`) laufen jetzt über einen gemeinsamen `oh_style_login.impersonated_request`-Helfer mit demselben iOS-Safari-Fingerabdruck. Die HA-seitigen Aufrufe (Supervisor/HA-Export) bleiben auf aiohttp, da sie nicht von Amazon-Fingerprinting betroffen sind.

## 2.11.24-rc1

- **Experiment Login (TLS-Impersonation)**: Die Diagnose aus 2.11.23-rc1 hat bewiesen, dass unser Cookie-Austausch echte, gültige App-Auth-Cookies liefert (`at-main`, `x-main`, `sess-at-main`, `session-token`, 2083-Byte-Antwort) — und Amazons Server `/api/users/me` **trotzdem** mit `401`/`X-Cache: Error from cloudfront` ablehnt, während dieselbe Anmeldung in der offiziellen Alexa-App funktioniert. Das deutet stark auf **TLS-/Client-Fingerprinting** durch Amazons CDN: Python/aiohttp hat einen erkennbar anderen TLS-Handshake als eine echte iOS-App. Die beiden blockierten App-API-Aufrufe (`/api/users/me`, `/api/endpoints`) laufen jetzt über `curl_cffi` mit einem echten iOS-Safari-TLS-Fingerabdruck (`safari18_4_ios`); die Cookies stammen weiterhin aus dem bestehenden Login-Flow. Neue Abhängigkeit `curl_cffi==0.11.4` (musl-Wheels für aarch64/amd64, passend zur Alpine-Basis). **Hinweis:** Falls der Login danach erfolgreich ist, aber Geräteoperationen (Liste/Gruppen) noch fehlschlagen, muss dieselbe Impersonation auch auf die laufende Geräte-API ausgeweitet werden — dieser Schritt validiert zunächst nur, ob Fingerprinting die Ursache ist.

## 2.11.23-rc1

- **Diagnose (Cookie-Austausch)**: Wichtige Beobachtung — jeder Login-Versuch erzeugt eine **neue** Geräteregistrierung im Amazon-Konto. Das beweist, dass `/auth/register` erfolgreich ist und ein gültiger Refresh-Token zurückkommt; das Problem liegt also eng zwischen `exchange_token` (Refresh-Token → Auth-Cookies) und `/api/users/me`. Verdacht: `exchange_token` liefert zwar `200 OK`, aber die zurückgegebenen Auth-Cookies sind leer/unbrauchbar, sodass `/api/users/me` nur die alten Website-Login-Cookies sieht und ablehnt. `exchange_token` protokolliert jetzt, **was** Amazon zurückschickt (Antwortgröße, Domains und Namen der gelieferten Cookies); diese Zusammenfassung erscheint bei einem 401 in der Fehlermeldung (`exchange=...`), um genau diesen Handoff sichtbar zu machen.

## 2.11.22-rc1

- **Fix-Versuch Login (Header-Parität)**: Die Diagnose aus 2.11.21-rc1 hat die letzten Verdachtsmomente ausgeschlossen: ausgehende IP ist die Wohnanschluss-IP und ändert sich im Login nicht (`ip_changed=False`), Cookies sind vollständig, App-Version stimmt. Die 401-Antwort enthält aber sowohl `x-amzn-RequestId` als auch `X-Cache: Error from cloudfront` — die Kombination zeigt, dass die Anfrage tatsächlich den Alexa-Anwendungsserver erreicht und *dieser* den 401 liefert (keine reine CloudFront-Blockade). Der einzige verbliebene konkrete Unterschied zur openHAB-Referenz waren zwei Standard-Header, die openHAB an jede Anfrage hängt (`DNT: 1`, `Upgrade-Insecure-Requests: 1`) — jetzt auch beim `/api/users/me`-Aufruf gesetzt.

## 2.11.21-rc1

- **Diagnose**: Die ausgehende IP aus 2.11.20-rc1 war die normale Wohnanschluss-IP, nicht die des gehosteten vServers — eine Rechenzentrums-IP scheidet damit als Ursache aus. Um zu prüfen, ob sich die ausgehende Amazon-Verbindung *innerhalb eines einzelnen Login-Durchlaufs* ändert (z.B. durch abweichendes Routing zwischen lokalem und öffentlichem Zugriff auf das Add-on), wird die ausgehende IP jetzt zusätzlich beim **Start** des Logins ermittelt und gespeichert. Schlägt der finale `/api/users/me`-Aufruf fehl, zeigt die Fehlermeldung jetzt `start_ip`, `ip_at_failure` und `ip_changed`, damit sich ein Wechsel der ausgehenden Adresse während des Logins zweifelsfrei erkennen (oder ausschließen) lässt.

## 2.11.20-rc1

- **Diagnose**: Die Diagnosedaten aus 2.11.19-rc1 zeigten `X-Cache: Error from cloudfront` bei ansonsten vollständigem, korrektem Cookie-Satz (`at-main`, `x-main`, `session-token` usw.) — ein starkes Indiz, dass die Ablehnung auf Amazons CloudFront-/Edge-Ebene passiert (z.B. Bot-/Anti-Fraud-Erkennung), nicht an fehlerhaften Zugangsdaten. Rechenzentrums-IPs werden von solcher Erkennung typischerweise strenger behandelt als Wohnanschlüsse. Die Fehlermeldung zeigt bei einem fehlgeschlagenen API-Aufruf jetzt zusätzlich die tatsächliche ausgehende IP-Adresse des Add-ons (ermittelt über einen externen IP-Echo-Dienst), damit sich prüfen lässt, ob die Amazon-Anfragen über eine Wohn-IP oder eine (ggf. auffällige) Server-/Hosting-IP laufen.

## 2.11.19-rc1

- **Fix**: `add_exchange_cookie` bevorzugte ein evtl. vorhandenes `Domain`-Feld im einzelnen Cookie-Objekt der `/ap/exchangetoken`-Antwort gegenüber dem Domain-Schlüssel der umgebenden Map. openHABs Referenzimplementierung verwendet dafür immer den Map-Schlüssel und ignoriert ein per-Cookie-Domain-Feld komplett — angeglichen, mit Regressionstest.
- **Diagnose**: Bei einem fehlgeschlagenen `GET`-API-Aufruf (z.B. `/api/users/me`) zeigt die Fehlerseite jetzt zusätzlich an, ob ein `csrf`-Header gesendet wurde, welche Cookie-Namen zu diesem Zeitpunkt vorhanden waren (keine Werte) und ausgewählte Response-Header (u.a. `Server`, `Via`, `X-Amzn-RequestId`, `X-Cache`, `X-Amz-Cf-*`) — damit sich bei einem erneuten leeren 401 erkennen lässt, ob die Ablehnung auf CDN-/Edge-Ebene oder in der eigentlichen Anwendung passiert.

## 2.11.18-rc1

- **Fix Login (veraltete deklarierte App-Version)**: `API_VERSION`/`DI_OS_VERSION` standen auf `2.2.623270.0`/`18.3.2` (iOS 18) — eingeführt in 2.11.8-rc1 mit der Annahme, eine neuere Versionsnummer sei "sicherer". Ein Abgleich mit den aktuell von der openHAB-`amazonechocontrol`-Binding verifizierten Konstanten zeigt aber `2.2.556530.0`/`16.6`. Amazon prüft vermutlich nicht "je neuer desto besser", sondern gegen tatsächlich existierende App-Builds — eine nicht existierende Versionskombination wurde clientseitig akzeptiert (Login/Registrierung liefen durch), aber serverseitig beim ersten echten API-Zugriff (`/api/users/me`) mit einem inhaltsleeren 401 abgelehnt. `API_VERSION`/`DI_OS_VERSION` jetzt auf die von openHAB verifizierten Werte gesetzt.

## 2.11.17-rc1

- **Kurskorrektur Login (Rückkehr zum openHAB-Referenzablauf)**: Die letzten drei Fixes (2.11.14/15/16-rc1) hatten den Login-Flow auf `amazon.de` umgestellt, basierend auf der `alexa-cookie`-Bibliothek als Referenz. Nach dem Fix wurde der Login zwar bis zur echten Amazon-Anmeldeseite erreicht, scheiterte danach aber weiterhin bei `/api/users/me` — auf **jedem** getesteten Marktplatz inkl. `amazon.de`. Ein direkter Abgleich mit dem tatsächlichen Vorbild dieses Moduls, der openHAB-`amazonechocontrol`-Binding (`Connection.java`), zeigt: Der komplette Flow (Sign-in-Seite, `assoc_handle`/`pageId`, App-Registrierung, `/api/users/me`, `/api/endpoints`) läuft dort **immer** über `amazon.com` — für alle Marktplätze, auch deutsche Konten — und funktioniert dort nachweislich. Die marktplatzspezifische Umstellung war also eine falsche Spur und wurde vollständig zurückgenommen: `DEFAULT_RETAIL_DOMAIN`/`_URL`/`DEFAULT_ALEXA_API` sind wieder `amazon.com`, `assoc_handle`/`pageId` sind wieder fest `amzn_dp_project_dee_ios`, `exchange_token` verwendet wieder `state["retailDomain"]`/`state["retailUrl"]` für Ziel-URL und `domain`-Feld (nicht mehr den `cookie_domain`-Parameter — das war der eigentliche Bug aus 2.11.13-rc1, der die EU-Fallbacks von Anfang an unbrauchbar machte), und der Marktplatz-Fallback-Loop in `register_app` wurde entfernt (openHAB kennt keinen Retry). Die defensive Redirect-Host-Weitergabe aus 2.11.15-rc1 bleibt erhalten. Falls der Login danach immer noch fehlschlägt, liegt die Ursache woanders als in der Marktplatz-Domain.

## 2.11.16-rc1

- **Fix Login (Amazons echte 404-Seite "Suchst du etwas?" auf amazon.de)**: `openid.assoc_handle`/`pageId` waren fest auf `amzn_dp_project_dee_ios` gesetzt — dieser Handle ist bei Amazon aber pro Marktplatz registriert. Laut der Referenzimplementierung `alexa-cookie` (Apollon77) wird für jeden Marktplatz außer `amazon.com` die TLD als Suffix angehängt (z.B. `amazon.de` → `amzn_dp_project_dee_ios_de`, `amazon.co.uk` → `..._uk`). Ohne dieses Suffix kennt Amazon.de die Seite schlicht nicht und lieferte ihre normale 404-Seite. Neue Funktion `assoc_handle_for()` berechnet das Suffix aus der Marktplatz-Domain; `build_openhab_login_url` nutzt sie jetzt für beide Parameter. Mit Regressionstests abgesichert.

## 2.11.15-rc1

- **Fix Login ("Seite nicht gefunden" nach dem Domain-Wechsel auf amazon.de)**: `handle_redirect` reichte den gerade proxied Host nicht an `proxied_url` weiter — bei einem relativen `Location`-Header (z.B. `/ap/...` ohne Host) fiel die Zielauflösung auf den hartkodierten Default `www.amazon.com` zurück. Das war unauffällig, solange der Standard-Marktplatz `amazon.com` war (Default == Fallback), ist seit 2.11.14-rc1 (Default jetzt `amazon.de`) aber sichtbar geworden: mitten im Login-Flow landete der Browser plötzlich wieder auf `amazon.com` statt `amazon.de` und lief ins Leere. `handle_redirect` bekommt jetzt den aktuellen Host explizit übergeben.

## 2.11.14-rc1

- **Fix Login (EU/DE-Accounts, Teil 3 — Kernursache)**: Der Login startete bisher immer fest auf `https://www.amazon.com/ap/signin`, unabhängig vom Konto. Amazon trennt NA- und EU-Konten auf Identitätsebene: Ein über `amazon.com` erzeugtes Access-Token ist NA-gebunden und wird von `alexa.amazon.de` (und anderen EU-Marktplätzen) grundsätzlich abgelehnt — daher konnten auch die Fallbacks aus 2.11.12/2.11.13 den Login für deutsche Konten nie retten, egal welche Cookie-Domain nachträglich angefragt wurde. Die Login-Startseite (`/ap/signin`), das `return_to`-Ziel, das Cookie-Seeding und die Registrierungs-Payload verwenden jetzt konsistent den echten Marktplatz (Default jetzt `amazon.de` statt `amazon.com`). Die zentrale App-Registrierung (`api.amazon.com/auth/register`) bleibt unverändert, da sie laut Referenzimplementierungen (openHAB/alexa-remote) marktplatzübergreifend zentral ist. Der Fallback auf andere Marktplätze (inkl. `amazon.com`) bleibt als Sicherheitsnetz erhalten, falls das Konto doch auf einem anderen Marktplatz registriert ist.

## 2.11.13-rc1

- **Fix Login (EU/DE-Accounts, Teil 2)**: Der in 2.11.12-rc1 eingeführte EU-Fallback schlug weiterhin fehl ("account not accessible on US or any EU Alexa marketplace"), weil `exchange_token` das übergebene `cookie_domain`-Argument nur für den `cookies`-Anfrage-Wrapper verwendete — das `domain`-Formularfeld und die Ziel-URL griffen weiterhin fest auf `state["retailDomain"]`/`state["retailUrl"]` (`amazon.com`) zurück. Dadurch wurden für `.amazon.de` angeforderte Cookies inkonsistent gegen den US-Exchange-Endpunkt ausgetauscht und von Amazon abgelehnt. `exchange_token` leitet Ziel-URL und `domain`-Feld jetzt korrekt aus dem übergebenen `cookie_domain` ab, sodass EU-Marktplätze tatsächlich eigene, gültige Cookies erhalten.

## 2.11.12-rc1

- **Fix Login (EU/DE-Accounts)**: Nach erfolgreichem Amazon-Login schlug der Callback mit `GET https://alexa.amazon.com/api/users/me failed (401)` fehl — bei deutschen (und anderen EU-) Accounts ist der Alexa-API-Endpunkt `alexa.amazon.de`, nicht `alexa.amazon.com`. `register_app` versucht nun bei 401 automatisch EU-Fallback-Domains (`amazon.de`, `.co.uk`, `.fr`, `.it`, `.es`) und verwendet den erfolgreichen Endpunkt für alle weiteren API-Aufrufe (inkl. `/api/endpoints`).

## 2.11.11-rc1

- **Fix**: `ValueError: not enough values to unpack` beim Login-Proxy behoben — `rewrite_html` hatte das Regex-Capture für den URL-Scheme (`https?`) vergessen, was bei jeder Amazon-Login-Seite einen 500-Fehler auslöste.
- **Fix**: Doppeltes Proxying von absoluten URLs behoben — nach dem Umschreiben von `https://host/path` durch `repl_absolute` traf die Relative-Pfad-Regel erneut zu und erzeugte doppelt-proxied URLs.

## 2.11.10-rc1

- **Fix Version**: `server_extended.py` (der tatsächliche Einstiegspunkt) zeigte noch `2.11.7-rc1`, weil es `server_clean.APP_VERSION` mit seinem eigenen Wert überschreibt. Auf `2.11.10-rc1` aktualisiert.
- **Fix Login (neuer Tab / 401 via Companion App)**: Login-Buttons öffnen keinen neuen Tab mehr (`target="_blank"` entfernt). Ein neues Fenster verliert die HA-Session bei Remote-/Nabu-Casa-Zugriff → 401. Login läuft jetzt im selben WebView.
- **Fix Login (Amazon-Fehlerseite lokal)**: Protokoll-relative URLs (`//host/path`) in Amazon-Login-Seiten werden jetzt durch den Proxy umgeschrieben. Vorher wurden `action="//www.amazon.com/ap/signin"`-Formularaktionen wegen `(?!/)` im Regex übersprungen, was dazu führte, dass der Browser direkt zu Amazon postete — Amazon sah eine nicht authentifizierte Anfrage und zeigte die „There was a problem"-Seite.
- **Fix Login (server_extended)**: `server_extended.py` importierte und installierte `alexa_login_rewrite_fix` (altes Patch-Modul das `oh_style_login.rewrite_html` durch eine Version mit `/auth/alexa-app/proxy/` Pfaden ersetzte) und registrierte eine eigene `/alexa-login` Route mit dem alten Proxy-Pfad — damit wurden alle Login-Fixes aus server_clean.py und oh_style_login.py effektiv überschrieben. Beide Overrides entfernt.

## 2.11.9-rc1

- **Fix Login (HA Companion App)**: Alle Login-Routen aus dem `/auth/`-Namespace verschoben. Die HA Companion App und der HA HTTP-Server interceptieren alle `/auth/*`-Pfade als eigene Auth-Endpunkte und gaben 401 zurück, bevor der Request das Add-on erreichte. Neue Pfade: `/alexa-login` (start), `/alexa-auth/...` (Proxy), `/api/auth-session`, `/api/logout`.

## 2.11.8-rc1

- **Fix Login**: `map-md`-Cookie enthielt eine veraltete hardcodierte App-Version (`2.2.443692`) statt der aktuellen `API_VERSION` — Amazon vergleicht diesen Wert intern.
- **Fix Login**: `API_VERSION` auf `2.2.623270.0` und `DI_OS_VERSION` auf `18.3.2` (iOS 18) aktualisiert — Amazon lehnt sehr alte iOS-Versionen für neue Gerät-Registrierungen zunehmend ab.
- **Fix Login**: `AMAZON_PROXY_HOSTS` um EU-Domains erweitert (`www.amazon.de`, `.co.uk`, `.fr`, `.it`, `.es`, `completion.amazon.de`, `fls-eu`, `unagi-eu`, `api.amazon.com`) — fehlende Hosts führten dazu dass Links im Login-Flow nicht durch den Proxy umgeleitet wurden.

## 2.11.5-rc1

- **Fix**: Der Amazon-Login verwendet wieder den historisch funktionierenden Proxy-Ablauf aus den frühen Versionen.
- **Fix**: Nur die URL-Erzeugung wurde angepasst: Browser-Weiterleitungen bleiben relativ im aktiven Home-Assistant-Ingress und verwenden niemals interne Hosts wie `homeassistant:8123`.
- **Cleanup**: Der zuletzt ergänzte vollständige Proxy-Ersatz wurde entfernt, da er den bewährten Login-Ablauf verändert und 500-Fehler ausgelöst hat.

## 2.11.3-rc1

- **Fix**: Der Amazon-Alexa-Login verwendet nicht mehr den unter Home-Assistant-Ingress problematischen Pfad `/auth/login`, sondern startet direkt über `/alexa-login`.
- **Fix**: Dadurch wird ein vorgelagerter `401 Unauthorized` vermieden, bevor der Request das Add-on erreicht.

## 2.8.3-rc1

- **Fix**: Die aktuelle HA→Alexa-Konfiguration wird beim Ausrollen jetzt direkt aus dem Editor an `/api/ha-export/deploy` gesendet.
- **Fix**: Das Schreiben von `alexa.yaml` hängt nicht mehr davon ab, ob der verzögerte Autosave bereits abgeschlossen wurde.
- **Fix**: Der veraltete Deployment-Aufruf ohne Request-Body wird abgefangen, damit keine leere oder veraltete persistente Konfiguration ausgerollt wird.
- **Diagnose**: Die Rückmeldung zeigt geschriebenen Pfad, Backup, Anzahl ausgewählter Entitäten und Ergebnis der Home-Assistant-Konfigurationsprüfung.

## 2.8.2-rc1

- **Fix**: Eine Request-Flut der Lifecycle-Prüfung wurde beseitigt. Zuvor löste praktisch jedes `input`- und `change`-Ereignis einen verzögerten Statusabruf aus; beim Tippen entstanden dadurch viele parallele Requests.
- **Performance**: Lifecycle-Abfragen werden jetzt dedupliziert, bei ausgeblendeter Seite ausgesetzt und nur noch bei Fokus, expliziten Statusänderungen sowie alle 60 Sekunden ausgeführt.
- **Performance**: Große Geräte- und Entity-Listen nutzen CSS-Containment und `content-visibility`, sodass außerhalb des sichtbaren Bereichs liegende Karten nicht sofort vollständig berechnet und gezeichnet werden.
- **Performance**: Die HA→Alexa-Konfigurationsseite belastet dadurch die gesamte Home-Assistant-Oberfläche deutlich weniger.

## 2.8.1-rc1

- **Performance**: Die HA→Alexa-Gerätekonfiguration reagiert jetzt unmittelbar auf Checkboxen, Namensfelder, Beschreibungen und Kategorien. Einzelne Änderungen lösen kein vollständiges Neurendern aller Geräte und Entitäten mehr aus.
- **Performance**: Neue zentrale Event-Verarbeitung per Event Delegation reduziert tausende einzelne Handler und vermeidet blockierende DOM-Arbeit während der Eingabe.
- **Autosave**: Änderungen werden mit 1 Sekunde Verzögerung gebündelt gespeichert. Die Serialisierung großer Konfigurationen erfolgt erst nach Ende der Eingabe und nicht mehr im unmittelbaren Eingabeereignis.
- **Autosave**: Beim Verlassen der Seite wird nur noch gespeichert, wenn tatsächlich ungespeicherte Änderungen vorhanden sind.

## 2.8.0-rc1

- **Architektur**: Persistenter ConfigStore als zentrale Datenquelle für die HA→Alexa-Konfiguration.
- **Cache**: Robuster Alexa-Gerätecache mit Migration, Diagnose und Hintergrundaktualisierung.
- **Export**: Deterministischer YAML-Generator mit atomischem Schreiben, Backups und Backup-Rotation.
- **Deployment**: Home-Assistant-Konfigurationsprüfung mit automatischem Rollback bei Fehlern.
- **UI**: Responsive Gerätekarten, Autosave, Bulk-Editor, Discovery-Vorschau und mobile Bedienung.
- **Prüfung**: Konsistenz-, Berechtigungs- und Lifecycle-Prüfungen für Deployment, Neustart und Alexa-Gerätesuche.
- **Qualität**: CI-Prüfungen für Python, JavaScript, Unit-Tests, App-Metadaten und Docker-Build.
- **Migration**: Automatische Übernahme bestehender 1.x-Konfigurationen und bestehender `alexa.yaml`-Auswahl.

## 1.5.0

- **Feature**: HA → Alexa Export-Manager erweitert: Geräte-Vorbereitung, Bulk-Aktionen und Vorschau der Alexa-Capabilities in der Export-Oberfläche (`/ha-export`).
- **Wartung**: Zusammenführung der UI-Verbesserungen aus 1.4.1 (immer sichtbarer Scrollbalken, Sticky-Tabellenkopf) mit dem Export-Manager.

## 1.4.1

- **UX**: Die Gerätetabelle scrollt jetzt in einem eigenen Bereich, der immer am unteren Bildschirmrand endet — der horizontale Scrollbalken ist dadurch jederzeit sichtbar, egal an welcher Stelle der Liste man sich befindet (vorher lag er erst ganz am Ende der Seite).
- **UX**: Spaltenüberschriften und Filterzeile bleiben beim vertikalen Scrollen durch die Geräteliste stehen (sticky) — inklusive „Alle auswählen"-Checkbox und Sortier-Pfeilen.
- **Fix**: Farbige Zeilen-Akzente (blau = Echo, grün = Smart Home) an das neue Tabellen-Layout angepasst.

## 1.4.0

- **Feature**: HA → Alexa Export-Manager (PR #41). Neue Seite `/ha-export` (Button „HA → Alexa" in der Toolbar) zum Konfigurieren, welche Home-Assistant-Geräte an Alexa exportiert werden, inklusive Import des bestehenden Alexa-YAML-Pakets, geprüftem Speichern der Konfiguration und Home-Assistant-Neustart aus der Oberfläche.

## 1.3.0

- **Feature**: Das Backend hält die Geräteliste jetzt selbst vor (Stale-While-Revalidate). Die Liste wird beim Add-on-Start einmal geladen, alle 15 Minuten im Hintergrund aufgefrischt und in `/data/devices_cache.json` gespeichert. Beim Öffnen der App erscheinen die Geräte dadurch sofort aus dem Zwischenspeicher, statt bei jedem Öffnen erst auf die Alexa-API zu warten.
- **Feature**: Ist der Zwischenspeicher älter als 60 Sekunden, wird er weiterhin sofort ausgeliefert und parallel im Hintergrund aktualisiert — die App bleibt schnell und die Daten aktuell.
- **Feature**: Löschen und Umbenennen pflegen den Zwischenspeicher direkt (gelöschte Geräte raus, umbenannte aktualisiert) — kein zusätzlicher Alexa-Abruf nötig, die Liste stimmt sofort.
- **UX**: Der „↻ Aktualisieren"-Button erzwingt jetzt einen frischen Abruf von Alexa (`?refresh=1`) und zeigt währenddessen „⏳ Lade…". Die Info-Karte zeigt an, wie alt der Zwischenspeicher ist („aktualisiert vor 3 min").
- **Robustheit**: Ein leeres Ergebnis durch einen vorübergehenden API-Fehler überschreibt einen vorhandenen guten Zwischenspeicher nicht mehr — die zuletzt bekannten Geräte bleiben erhalten.

## 1.2.6

- **Feature**: Bulk-Löschen läuft jetzt als serverseitiger Hintergrund-Job im Add-on statt im Browser. Der Vorgang läuft weiter, auch wenn die Seite geschlossen oder verlassen wird.
- **UX**: Beim Zurückkehren auf die Seite wird ein laufender Löschvorgang automatisch erkannt und der Live-Fortschritt (Zähler, Fortschrittstext, ausgegraute aktuelle Zeile, verschwindende Zeilen) nahtlos weiter angezeigt. Ist der Job in der Zwischenzeit fertig geworden, erscheint einmalig die Zusammenfassung.
- **API**: Neue Endpunkte `POST /api/devices/delete-job` (Start), `GET /api/devices/delete-job` (Status), `POST /api/devices/delete-job/cancel` (Abbruch). Der Job-Status wird nach `/data/delete_job.json` persistiert; wird das Add-on mitten im Job neu gestartet, wird der Job beim nächsten Statusabruf als „unterbrochen" gemeldet statt fälschlich als laufend.
- **Schutz**: Es kann immer nur ein Löschvorgang gleichzeitig laufen (HTTP 409 beim Startversuch eines zweiten); die Seite zeigt dann den Fortschritt des laufenden Jobs an.

## 1.2.5

- **UX**: Live-Fortschritt beim Bulk-Löschen. Die Geräte werden jetzt einzeln nacheinander gelöscht: Jede Zeile wird während des Löschens ausgegraut und verschwindet sofort nach Erfolg, der Gerätezähler in der Info-Karte zählt live herunter, und in der Tabellen-Toolbar läuft eine Fortschrittsanzeige mit („🗑 Lösche 3/17: Gerätename…").
- **UX**: Neuer Button „✕ Abbrechen" während des Löschvorgangs — stoppt nach dem aktuell laufenden Gerät. Bereits gelöschte Geräte bleiben gelöscht; die Zusammenfassung weist den Abbruch aus.
- **UX**: Fehler einzelner Geräte brechen den Vorgang nicht mehr ab; sie werden gesammelt und am Ende zusammengefasst gemeldet.

## 1.2.4

- **Performance**: Winner-Cache — die Mutation, die beim Löschen bzw. Umbenennen zuletzt nachweislich funktioniert hat, wird in `/data/api_hints.json` gespeichert und beim nächsten Mal direkt zuerst ausgeführt (mit Verifikation). Die volle Kandidaten-Leiter läuft nur noch, wenn der gespeicherte Weg nicht mehr funktioniert. Das Löschen weiterer Geräte ist dadurch deutlich schneller.
- **Performance**: Die abgeschaltete Phoenix-v2-API wird nach dem ersten 400/403/404 für die Prozess-Laufzeit gemerkt und nicht mehr bei jedem Gerät erneut angefragt.
- **UX**: Nach erfolgreichem Löschen oder Umbenennen wird die Geräteliste automatisch neu geladen — Gerätezähler in der Info-Karte und Filter-Zähler stimmen sofort, ohne manuellen Reload. Aktive Spaltenfilter und die Sortierung bleiben beim Auto-Refresh erhalten.

## 1.2.3

- **Feature**: Schema-gesteuertes Löschen/Umbenennen per GraphQL-Introspection. Die 1.2.2-Probe hat gezeigt, dass die Nexus-API lebt, aber ein anderes Schema hat als vermutet (`deleteEndpoint` existiert nicht, `LegacyIdentifiers` hat kein `legacyApplianceIdentifier`). Statt weiter Namen zu raten, fragt das Add-on jetzt das Schema zur Laufzeit ab (`__type`-Introspection): Es sucht alle Mutationen, deren Name nach Löschen (`delete|forget|remove|unlink|deregister` + `endpoint|appliance|device|entity`) bzw. Umbenennen (`rename|friendlyName|set/update…name`) aussieht, konstruiert den Aufruf automatisch aus den introspektierten Argument-Typen (inkl. Input-Objekten und Listen) und führt ihn aus — mit Sicherheitsnetz: Eine Mutation wird nur ausgeführt, wenn die Endpoint-ID (und beim Umbenennen der neue Name) nachweislich in die Variablen gebunden wurde; parameterlose „deleteAll"-artige Mutationen können so nie ausgelöst werden. Erfolg zählt weiterhin erst nach Verifikation gegen `behaviors/entities`.
- **Fix**: Die `endpoints`-Query verwendet nur noch Felder, die das Live-Schema laut Validierungsfehlern kennt (kein `latencyTolerance`, kein `legacyApplianceIdentifier`).
- **Debug**: Delete-Probe zeigt neu die Schema-Discovery: Anzahl und geräte-relevante Namen aller verfügbaren Mutationen (`graphql_mutations_device_related`), Felder von `LegacyIdentifiers` und `Endpoint` sowie pro versuchter Mutation die generierte Query und die Antwort.

## 1.2.2

- **Fix**: Umstellung auf die moderne GraphQL-API (`POST /nexus/v1/graphql`). Die Delete-Probe hat gezeigt, dass die komplette Phoenix-v2-API (`GET /api/phoenix*`) für migrierte Accounts nur noch HTTP 400 liefert — Amazon hat sie abgeschaltet; openHAB und alexa-remote2 mussten aus demselben Grund auf GraphQL umstellen. Löschen und Umbenennen lösen das Gerät jetzt zuerst über die GraphQL-`endpoints`-Query auf (liefert `legacyIdentifiers.legacyApplianceIdentifier.applianceId` im Format `SKILL_…`/`AAA_…`) und verwenden diese ID für `DELETE`/`PUT /api/phoenix/appliance/…`. Zusätzlich werden GraphQL-Mutationen (`deleteEndpoint`, `setFriendlyName`, `updateEndpoint`) als Kandidaten probiert. Wie immer gilt ein Versuch erst nach Verifikation gegen `behaviors/entities` als Erfolg.
- **Debug**: Delete-Probe zeigt neu `graphql_lookup`/`graphql_endpoint` — Status, Fehlermeldungen und den gefundenen Endpoint-Datensatz der GraphQL-API. Falls weiterhin kein Kandidat greift, zeigt diese Ausgabe exakt, welche Schema-Felder die API akzeptiert.

## 1.2.1

- **Fix**: Löschen von v3-Skill-Geräten (openHAB3) löst jetzt zuerst die echte Phoenix-`applianceId` auf. Phoenix führt Skill-Geräte intern unter einer eigenen ID (Format `SKILL_<base64>_<uuid>` bzw. `AAA_…`), nicht unter der behaviors-UUID — deshalb liefen alle bisherigen Kandidaten auf 404 oder No-Op. Neu: `GET /api/phoenix` wird abgerufen, das verschachtelte (mehrfach JSON-stringifizierte) `networkDetail` durchsucht und das Gerät per `entityId` gefunden; anschließend `DELETE /api/phoenix/appliance/{applianceId}` mit der dort hinterlegten ID — derselbe Weg, den auch alexa-remote2 (ioBroker) verwendet. Die bisherigen Kandidaten bleiben als Fallback, inklusive Verifikation gegen `behaviors/entities`.
- **Fix**: Umbenennen von Smart-Home-Geräten nutzt denselben Phoenix-Lookup: `PUT /api/phoenix/appliance/{applianceId}` mit der aufgelösten ID (einfacher Body und vollständiger Appliance-Datensatz mit neuem `friendlyName`), ebenfalls mit Verifikation.
- **Fix**: Probe-Ergebnisse überschreiben sich nicht mehr gegenseitig, wenn zwei Kandidaten denselben Pfad mit unterschiedlichem Body verwenden (Key-Kollision bei `POST /api/phoenix/smarthome/appliance`).
- **Debug**: Delete-Probe zeigt neu `phoenix_network_lookup` — den in `GET /api/phoenix` gefundenen Appliance-Datensatz zum Gerät.

## 1.2.0

- **Feature**: Geräte umbenennen — neuer ✏️-Button in jeder Tabellenzeile. Echo-Geräte werden über `PUT /api/devices-v2/device/{serial}` (mit `accountName`) umbenannt. Smart-Home-Geräte werden nach dem bewährten Kandidaten-Prinzip über cookie-authentifizierte Web-API-Endpunkte versucht (`PUT /api/phoenix/appliance/…`, `PUT /api/behaviors/entities/…`); nach jedem 2xx wird gegen `behaviors/entities` verifiziert, dass der neue Name wirklich übernommen wurde. Falls kein Kandidat bestätigt wird, erscheint der Hinweis, das Gerät in der Skill-Quelle (z.B. openHAB, Home Assistant) umzubenennen.
- **Feature**: Spalten-Sortierung — Klick auf einen Spaltenkopf sortiert die Tabelle auf-/absteigend (Name, Typ, Skill, Hersteller, Raum, Seriennummer, Quelle, Online-Status). Der aktive Sortierpfeil (▲/▼) wird im Header angezeigt.
- **Feature**: CSV-Export — neuer Button „⬇ CSV" in der Tabellen-Toolbar exportiert die aktuell gefilterte Geräteliste als Semikolon-getrennte CSV-Datei (UTF-8 mit BOM, direkt in Excel/LibreOffice öffenbar).
- **Cleanup**: Alte Legacy-Serverdateien entfernt (`server.py`, `server_patched.py`, `server_patched_entry.py`, `server_app_entry.py`, `alexa_openhab_login.py`, `login_result_patch.py`). Aktiv sind nur noch `server_clean.py` und `oh_style_login.py`; der Dockerfile-Normalisierungsblock für die historischen Syntax-Artefakte wurde durch einen einfachen `py_compile`-Check ersetzt.
- **Docs**: `DOCS.md` und `README.md` auf den aktuellen Stand gebracht — die veraltete LWA-/OAuth-Konfigurationsanleitung wurde durch den tatsächlichen Alexa-Web-Login-Ablauf ersetzt; Funktionsliste aktualisiert.
