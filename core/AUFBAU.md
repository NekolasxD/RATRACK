# RATRACK · Montage des 16-HE-Cores

**F03.5 · Prototyp · alle Maße in mm**
Rahmen 530 × 630 × 760, mit Füßen 558 × 630 × 771. Vorne ist die Seite mit 80 mm Achsabstand. Die Rackebenen liegen 500 mm auseinander. [STEP](RATRACK.step) · [Einkauf](BOM.html) · [Druckteile](print) · [Bohrschablonen](jigs)

## 1 · Vor der Bestellung

| Profil 2020 I-Typ, Nut 5, vier offene Seiten | Anzahl | Schnittlänge |
|---|---:|---:|
| Längsträger oben und unten | 4 | 630 |
| Eckpfosten | 4 | 720 |
| Schienenpfosten | 4 | 720 |
| Querträger oben und unten | 8 | 490 |
| Seitliche Mittelstreben | 2 | 447 |

Gesamt 13,094 m. Zuschnitte rechtwinklig, paarweise gleich lang. Vier Penn-Elcom R0863/2MM-16. Die nutzbare Breite hängt vom genauen Schienenquerschnitt ab. Erst ein Muster aus zwei Reststücken montieren. Prüfe, dass der M5-Kopf hinter die Nutlippen gleitet, anliegt und sich mit einem geraden 3-mm-Innensechskant durch die Zugangsbohrung festziehen lässt. Auch zwei benachbarte Köpfe an einer Ecke testen.

| Verbindung | Material |
|---|---|
| Blind Joints | 36 × M5×16 ISO 7380-1 |
| 36 Innenwinkel | 72 × M4×10, 72 Nutensteine M4 |
| 4 Füße | 8 × M4×12, 8 Nutensteine M4 |
| 4 Schienen | 12 × M4×8, 12 Nutensteine M4, 12 Scheiben DIN 125 M4 |
| Schienenausgleich | je 12 Passscheiben DIN 988 5×10×0,20 und 5×10×0,25 als Ausgangswert |

Insgesamt 92 Nutensteine M4 für Nut 5. Vor dem Schließen des Rahmens einschieben. Bei jeder Verbindung prüfen, dass die Schraube greift und vor dem Nutgrund klemmt.

## 2 · Druck und Werkzeug

[Inside46](print/Inside46.stl) 36-mal mit flacher Rippe unten, [Foot120](print/Foot120.stl) viermal mit Schraubentaschen oben. Erst je ein Muster drucken. PETG, 0,2 mm Schichthöhe und fünf Außenwände sind Startwerte. Füße dicht drucken. Prüfe Sitz und Schraubentiefe. Für Lasten gibt es keine Freigabe.

Benötigt werden Messschieber, Winkel, Stahllineal, Markierstift, Zwingen, Bohrständer, Ø4-Metallbohrer, Entgrater, M5×0,8-Gewindebohrer mit Windeisen, geeignetes Schneidmittel, Innensechskant 2,5 und 3 mm. Schutzbrille verwenden. Profil und Lehre festspannen. Keine Handschuhe an rotierenden Werkzeugen. Späne nur bei Stillstand entfernen.

## 3 · Werkzeugzugänge bohren

Lehren in Originalgröße mit dem U nach oben drucken. Kanal 20,4 breit. Führungsloch Ø4,2 für Ø4-Bohrer. Die Kunststofflehre dient zur Positionierung. Nach Möglichkeit erst markieren, dann an der Ständerbohrmaschine bohren. Nicht mit dem Bohrer in der Lehre reiben. Sitz auf Reststück prüfen und Spiel gleichmäßig ausmitteln. Flache Stirnseite des Profils an den inneren Anschlag schieben. Die Kerben an der Seitenwand identifizieren die Lehre.

**Jeden 630er dauerhaft vorne markieren.** Oben/unten bezeichnet die senkrechte Durchgangsachse Z, links/rechts die Querachse X. Jede Bohrung geht ganz durch das Profil. Die 10er Bohrungen kreuzen sich absichtlich.

| Lehre | Kerben | Anschlag | Bohrrichtung | ab Anschlag | ab Vorderkante |
|---|---:|---|---|---|---|
| [A](jigs/A.stl) | 1 | vorn | Z | 10, 80 | 10, 80 |
| [B](jigs/B.stl) | 2 | vorn | X | 10, 105 | 10, 105 |
| [C](jigs/C.stl) | 3 | hinten | Z | 10, 83 | 620, 547 |
| [D](jigs/D.stl) | 4 | hinten | X | 10, 108 | 620, 522 |

A bis D an allen vier 630ern anwenden. Für X das Profil eine Vierteldrehung drehen. Die Bohrmitte liegt immer 10 von der Seitenkante. Anschließend die vier Schienenpfosten separat markieren. Bei 360 eine Linie über beide Seiten ziehen. Die beiden Sichtschlitze von [M](jigs/M.stl) auf die Linie setzen und einmal je Pfosten von vorne nach hinten durchbohren. **Die vier Eckpfosten bleiben ohne Querbohrung.** [T](jigs/T.stl) mit fünf Kerben ist nur für die spätere 760er Tür gedacht.

Kontrolle vor der Montage: 32 Durchgangsbohrungen in den Längsträgern und vier in den Schienenpfosten. Alle Kanten entgraten. Bei veränderter Tiefe oder Pfostenposition die Lehren nicht ungeprüft wiederverwenden.

## 4 · Gewinde und Vormontage

Beide Stirnseiten aller acht Pfosten, aller acht Querträger und der zwei Mittelstreben mit M5 versehen. Erst prüfen, ob der Profilkern geeignet ist. Mindestens 16 nutzbare Gewindetiefe. Die vier Längsträger bekommen keine Stirngewinde. Alle 36 Schrauben lose eindrehen. Unter den Köpfen etwas mehr als die gemessene Nutlippendicke lassen.

Pro Seite die Mittelstrebe über die offenen Nutenden in beide Schienenpfosten einschieben. Auf halbe Höhe setzen und über die mittigen Werkzeuglöcher anziehen. Je zwei Winkel ober- und unterhalb der Strebe montieren, insgesamt acht für beide H-Rahmen. Die Distanz zwischen den Pfostenachsen beträgt 467.

## 5 · Rahmen zusammenstecken

1. Beide H-Rahmen mit je zwei Längsträgern verbinden. Die vier Schraubenköpfe gleichzeitig von den offenen Enden in die einander zugewandten Nuten schieben. Pfostenachsen auf 80 und 547 ab vorn legen. Oben und unten locker anziehen.
2. Beide Seitenteile parallel aufstellen und abstützen. Die mittleren Querträger von vorn und hinten in die inneren seitlichen Nuten der Längsträger einschieben. Auf 105 und 522 setzen. Vor den äußeren Querträgern müssen diese innenliegenden Teile eingefädelt sein.
3. Eckpfosten von den offenen Enden einführen. Die übrigen Querträger bei 10 und 620 montieren. Werkzeuge von außen ansetzen. Prüfe alle Diagonalen paarweise und ziehe die Verbindungen schrittweise nach Herstellervorgabe an.
4. Winkel verteilen: acht innen an den Ecken der seitlichen Rahmenfelder, acht in der Ebene von Boden und Deckel, acht an den Schienenpfosten zu den Längsträgern in Richtung Rackmitte, acht an den Mittelstreben aus Schritt 4 und vier in den rückwärtigen Ecken. Die Schrauben liegen jeweils 35 vom Innenknick. Kunststoff nicht zerquetschen.
5. Foot120 längs unter die Schienenpfosten setzen. Mittelpunkte bei 80 und 547, Schrauben je 18 davor und dahinter. Taschen zum Boden. Die mittlere Öffnung hält den Werkzeugzugang frei.

## 6 · Penn-Elcom-Schienen

Die Lochflächen weisen nach vorn bzw. hinten. Die seitlichen Rückkantungen zeigen zur Rackmitte. Schienenunterkante 22,8 über Rahmenunterkante ohne Fuß. Seitliche Löcher 2, 8 und 15 von unten verwenden. Sollhöhen 91,08 / 357,78 / 668,93. Je Schraube von innen nach außen Schraubenkopf, DIN 125, Schienenblech, Ausgleichsscheiben, Profil mit Nutenstein. Erst messen, dann die 0,45 je Seite anpassen. Lochmittenabstand links/rechts 465,1 oben, mittig und unten mit realer Frontplatte prüfen.

## 7 · Abnahme

Alle Füße müssen plan aufliegen. Auf lose Verbindungen, Kippeln, Winkelrisse, Spiel und Veränderungen nach dem ersten Aufbau prüfen. Die hinteren Winkel beginnen 610,5 ab vorn. Kabel und tiefe Geräte dort gesondert prüfen.

**Keine nachgewiesene Traglast und keine integrierte Kippsicherung.** Vor dem Betrieb mit Auszügen eine geeignete mechanische Sicherung vorsehen. Keine Lastprobe mit ausgezogenem Gerät am ungesicherten Rack. Frühere Simulationen betreffen andere Varianten.
