# Stereo Echo am Octatrack MKII

30. Dezember 2026 · OS 1.40C · Test-Base 2db94123a84b2d8a · privater RAM-Test

Paket-SHA256 `e83618f12df64d3c02bfde57ceaaea5c9e089f4013b34c7c1618608ad0f18743`

## Bedienung und Last

FX2-ID 30 ließ sich einzeln und auf allen acht Tracks des leeren Testpatterns auswählen. DELAY blieb separat verfügbar. Die Hauptseite zeigte TIME, FB, SPRD, BASE, WDTH und MIX. SETUP B schaltete TAPE aus und wieder ein. Im Test liefen 12 Partwechsel und 600 MIDI-Aktionen mit 176 Patternwechseln durch.

H01 mit vier Trigs pro Track auf T1 bis T6, drei Messungen à acht Sekunden je Zustand, ohne USB Audio. Slot 1 der Static-Maschine auf T1 war leer. Die Lastmessung ist daher nur für dieses Pattern aussagekräftig.

| Zustand | CPU | Frame im Mittel | Frame-Maximum |
| --- | ---: | ---: | ---: |
| Ausgangszustand | 46,2 % | 29,6 % | 69,6 % |
| Geladen, unbenutzt | 46,7 % | 29,6 % | 69,5 % |
| T1 FX2 aktiv | 48,4 % | 30,0 % | 74,7 % |

Keine übersprungenen Frames. Die separate Prüfung der FX-Auswahl erreichte 32,1 % auf dem leeren und 70,6 % auf dem dichteren Pattern, jeweils ohne Aussetzer im Frame-Zähler oder Hänger.

## Digitaler Ausgang

H02, T1 Static Slot 2 Rhodes, Trigs 1/5/9/13, 120 BPM, TIME 47, FB 0. Lokal über USB Audio 0.4.3-experimental bei 44,1 kHz aufgenommen. Die WAV-Dateien enthalten MAIN und CUE von USB 17–20. Für jedes Stereopaar wurden beide Kanäle einzeln mit der trockenen Aufnahme kreuzkorreliert. Die Differenz der Positionen ergibt den relativen Versatz.

| SPRD | MAIN rechts − links | CUE rechts − links |
| --- | ---: | ---: |
| −2,0 % | −331 Samples | −331 Samples |
| 0,0 % | 0 Samples | 0 Samples |
| +2,0 % | +331 Samples | +331 Samples |

Bei MIX 64 und +2 % ergab die Anpassung der zeitlich ausgerichteten Referenzen mit MIX 0 und 127 auf allen vier Kanälen je −3,01 dB für Dry und Wet. Die drei Wet-Aufnahmen von je 8,01 s enthielten keine erkannten Dropouts. Der Klickdetektor meldete pro Kanal zwei Ereignisse pro Sekunde auch bei MIX 0. Die stärkste Spitze lag nach Ausrichtung an derselben Stelle im Sample. Ein Nachweis vollständiger Klickfreiheit steht aus. Mit USB Audio betrug der höchste in diesen Messfenstern beobachtete Frame-Wert 84,4 %, ohne übersprungene Frames.

Die Trig-Masken von H01 bis H04 und die Prüfsummen aller vier aktiven und gespeicherten Parts in Bank H entsprachen nach dem Audiotest wieder dem Ausgangszustand. Lokale Messdaten liegen unter `~/.modwerk/tape-spread/hardware/`. Der Test umfasst weder dauerhafte Installation noch Parallelbetrieb mit dem gespeicherten Modulset.

Der anschließende Hörtest lief 180 Sekunden mit dem ersten Paket. Nach dem automatischen Entladen und dem Wiederherstellen des Test-Parts stimmten die vier Part-Prüfsummen und die Trig-Masken erneut überein. Nach dem RAM-Neustart waren Base, Set-ID, Inventar und Slots wieder identisch mit dem Ausgangszustand, einschließlich DUCK auf T2 FX2.

## SYNC auf SETUP D

Paket-SHA256 `116d273418773e9d12369ff6ce4f652f574034d3c4fea1722d790c6bc885210b`

Nur lokal geprüft. Im MKII-Emulator blieb T1 FX2 auf ID 30, während D SYNC von ON auf OFF und zurück stellte. Die beiden Anzeigen und die Werte 0 und 1 stimmten überein. Der USB-Zähler meldete 12 abgelehnte Anfragen. Der Test endete mit erfolgreichem Rückbau. Keine Hardwareprüfung dieses Pakets.

Der Impulstest mit internem TIME-Wert 47 ergab bei 90 und 120 BPM mit SYNC ON jeweils 22049 und 16537 Samples, mit SYNC OFF beide Male 66149 Samples. Der Vergleich mit der Originalroutine, die Tests für den rechten Versatz und die MIX-Kurve liefen fehlerfrei.

### MKII mit SYNC und numerischer TIME-Anzeige

Am 30. Dezember 2026 lief `116d273418773e9d` auf der Entwicklungs-Base 2db94123a84b2d8a. Der Nutzer wollte direkt selbst hören. Deshalb wurde der automatische Durchlauf bei Schritt 7 per Interrupt beendet. Das Protokoll meldet den Abbruch als Fehler. Der Rückbau und der Vergleich der Part-Kopien bestanden. MIDI-Dauertest und Lastkurve wurden für diesen Build ausgelassen.

Im anschließenden Hörtest auf H02 T1 FX2 waren SYNC und TAPE beim Start aktiv. Der Nutzer wünschte bei SYNC ON nur musikalische Schritte einschließlich punktierter Werte. Es gab keine Audioaufnahme. Eine Aussage zur Klangqualität liegt nicht vor.

## Musikalische TIME-Schritte

Paket-SHA256 `6efe5bd00e897c1d82b8cc8cd908cccef991599b094f7f6f13f80e40b7496b30`

Der ColdFire-Test ruft den gepackten Anzeigeformatierer und die Zeitberechnung für T1, T4 und T7 auf. Alle 768 Kombinationen aus Track, SYNC und TIME ergaben den erwarteten Text und den passenden internen Zeitwert. Das nicht ausgewählte Track-Setup hatte jeweils den umgekehrten SYNC-Wert. Die Impulstests für Tempo, Spread, MIX und das unveränderte DELAY liefen durch.

Im UI-Emulator und auf dem MKII waren `1/8` und `1/8.` auf A zu sehen. Der Emulator zeigte drei abgelehnte USB-Anfragen, wechselte SYNC auf 0 und 1 und kehrte zum Ausgangszustand zurück.

Der Nutzer testete `6efe5bd00e897c1d` auf H02 T1 FX2 mit Rhodes selbst. Seine Rückmeldung war „passt!“. Der RAM-Test endete nach 46 Sekunden. Der höchste abgelesene Frame-Wert lag bei 55,4 % ohne übersprungene Frames. Kein vollständiger automatischer Lastlauf, keine Audioaufnahme, keine dauerhafte Installation. Die Kopien der vier H-Parts und die Trig-Masken H01 bis H04 stimmten nach dem Rückbau überein. Nach der USB-Neuverbindung waren Base, Set-ID, alle 13 Module und die Slot-Belegung einschließlich DUCK auf T2 FX2 identisch zum Start.
