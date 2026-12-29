# Stereo Echo · privater MKII-Prototyp

FX2 für OS 1.40C. Das originale DELAY bleibt im Menü. Stereo Echo verwendet den Delaypuffer des gewählten Tracks und hat eine eigene FX2-ID (30). Ist diese ID schon vergeben, muss die Base die Auswahl ablehnen. Nur für lokale Tests.

| Regler | Funktion |
| --- | --- |
| A TIME | Zeit links als Notenwert oder freier Wert. Tempo-Sync und Tape-Gleiten sind voreingestellt. |
| B FB | Rückkopplung. Bei hohem Feedback wachsen die Abstände der beiden Kanäle über mehrere Wiederholungen. |
| C SPRD | Rechte Zeit relativ zur linken, −6,4 bis +6,3 Prozent. Mitte 64 entspricht 0,0. |
| D BASE | Hochpass im Feedback. |
| E WDTH | Breite des Filterbereichs ab BASE. |
| F MIX | Equal Power. 0 trocken, 64 jeweils −3 dB, 127 nur Echo. Startwert 32. |

Zweimal FX2 öffnet SETUP. B schaltet TAPE, D schaltet SYNC. Beide starten auf ON.

- SYNC ON bietet ausschließlich Notenwerte von `1/256` bis `1/2`. Ein Punkt rechts verlängert die Zeit um die Hälfte. Bei 120 BPM dauert `1/8` 250 ms, der Startwert `1/8.` 375 ms und `1/4` 500 ms. Bei 90 BPM dauert der Startwert 500 ms.
- Die 128 internen TIME-Positionen rasten auf den nächstgelegenen Notenwert ein. Genau in der Mitte gilt der längere Wert. Für lange Noten musst du den Regler weiter drehen. Auch Parameterlocks verwenden dieses Raster.
- SYNC OFF nutzt die 128 freien Werte des originalen DELAY. Die Anzeige reicht von 1 bis 128. Der Startwert 48 ergibt bei jedem Tempo etwa 1,5 s. Das Umschalten kann die laufende Echozeit deutlich ändern.

Der Eingang zum Echo bleibt auch bei MIX 0 offen. Beim Aufdrehen können frühere Signale noch im Echo liegen. Die rechte Verzögerung ist auf 16 bis 176400 Samples begrenzt. Änderungen von SPRD springen auf den neuen Abgriff und können bei laufendem Signal hörbar sein.

## Lokale Prüfung

Im Projektordner baut `bash package.sh` das private Paket in `out/`. Der Build setzt den lokalen SDK-Arbeitsordner unter `~/.modwerk/tape-spread/private`, die geprüfte Originalversion 1.40C und das lokale Docker-Image voraus. `bash verify.sh` führt die Delay-Routine des lokalen OS mit dem Paketcode im ColdFire-Emulator aus. Die Tests modellieren DMA synchron. Sie messen keine Hardwarelast. Die drei Eingriffe sind an OS 1.40C gebunden. Keine Freigabe für eine Installation auf Hardware.

## Teststand

Der Emulator hat das Paket e83618f12df64d3c… auf der Entwicklungs-Base 2db94123a84b2d8a… als ID 30 auf T1 FX2 ausgewählt. Der erste Build zeigte auf SETUP nur TAPE, C +20 ergab 2,0. Die sechs abgelehnten USB-Anfragen im Testbericht sind nicht geklärt. Der Test endete mit erfolgreicher Rückkehr zur vorherigen Konfiguration. Der [RAM-Test am MKII](TESTING.md) umfasst FX2, Last, MIDI und die Messung der digitalen Ausgänge.

Die separate Impulsmessung in out/verified.log bestätigt die Zeit und die Equal-Power-Kurve. Den Hörvergleich in out/Stereo-Echo.wav erzeugt tests/demo.py aus einem synthetischen Akkord im Delay-Emulator. Die drei Durchgänge haben 0, +2 und +6,3 Prozent Spread bei 120 BPM. Das Verzeichnis out enthält lokale Testdaten und einen Verweis auf das private OS. Nicht veröffentlichen.
