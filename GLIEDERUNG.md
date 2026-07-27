# Emergente Zeit im Page-Wootters-Modell
## Gliederung und Schreibplan

**Textsorte:** Eigenständige Reproduktion eines bekannten Resultats (Page & Wootters 1983)
mit eigenen numerischen Experimenten zur Robustheit. Kein Anspruch auf neue Physik.
Diese Einordnung gehört wörtlich in die Einleitung — sie ist die Stärke der Arbeit,
nicht ihre Schwäche.

**Budget:** ursprünglich ca. 55 Seiten Fließtext. Die Seitenangaben in
dieser Gliederung waren Schätzungen VOR Entstehen der Arbeit; sie wurden
am 2026-07-25 an den tatsächlichen Stand angepasst (Messung aus dem
Inhaltsverzeichnis des Builds). Beschluss vom selben Tag: Anhänge zählen
nicht zum Fließtext-Budget; es wird nicht gekürzt, um ein Budget
einzuhalten. Ist-Stand Fließtext (Kap. 1–14): 51 Seiten.

**⚠️ Ist-Seitenzahlen sind VORLÄUFIG.** Sie stammen aus Builds ohne die
echten Pakete `siunitx` und `babel/ngerman` (Sandbox-Ersatz). Ohne
`ngerman` trennt LaTeX nach englischen Mustern — Zeilen- und
Seitenumbrüche und damit alle Seitenzahlen ändern sich mit dem
Referenzbuild auf dem Zielrechner. Siehe `paper/ENDABNAHME.md`,
Punkt 0.1 (Blocker). Danach hier nachtragen.

---

## Teil I — Warum die Frage überhaupt entsteht (rev. 16 S. — ist: 13)

### 1. Einleitung (3 S. — ist: 3)
- Fragestellung: Was bedeutet Zeit, wenn die Raumzeit selbst quantisiert wird?
- Was diese Arbeit leistet und was nicht (s. o., explizit)
- Aufbau

### 2. Zwei unvereinbare Theorien (5 S. — ist: 4; enthält 2.1 Notation)
- ART: Metrik als dynamisches Feld, Hintergrundunabhängigkeit
- QM: Zeit als externer Parameter, nicht als Observable
- Paulis Argument (1933): Zeitoperator ⇒ kein Grundzustand ⇒ instabile Materie
  → Der externe Zeitparameter ist keine Nachlässigkeit, sondern erzwungen

### 3. Der historische Vereinheitlichungsversuch (rev. 3 S. — ist: 3)
- Kaluza 1919: 5D-Metrik, Abzählung 10 → 15 Komponenten
- Klein 1926: Kompaktifizierung, quantisierter Impuls als elektrische Ladung
- Scheitern: Skalarfeld, Modulistabilisierung, Zylinderbedingung, falsche Massenskala
- Pointe: rein klassische Theorie, quantisiert die Gravitation nicht

### 4. Warum sich Gravitation nicht quantisieren lässt (5 S. — ist: 3)
- Störungsansatz g = η + h
- Dimensionsanalyse: [G] = Masse^-2, effektive Kopplung G·E²
- Nichtrenormierbarkeit, Planck-Skala als Zusammenbruchspunkt
- Konzeptuelle Ebene: Superposition von Kausalstrukturen, Lochargument

---

## Teil II — Das Problem der Zeit und der PaW-Ausweg (14 S. — ist: 9)

### 5. Die Wheeler-DeWitt-Gleichung (5 S. — ist: 3)
- Kanonische Quantisierung, Constraint Ĥψ = 0
- Das Problem der Zeit in drei Varianten
- Ehrlicher Zwischenruf: Die Gleichung ist im Allgemeinen nicht wohldefiniert
  (Operatorordnung, kein Maß auf dem Superraum)

### 6. Der relationale Ausweg (5 S. — ist: 3)
- Page & Wootters 1983: Zeit als Korrelation, nicht als Bühne
- Bedingte Wahrscheinlichkeiten statt externer Evolution
- Rovelli, relationale QM
- Experimentelle Umsetzung (Moreva et al. 2014)

### 7. Bekannte Einwände (4 S. — ist: 3)
- Kuchař 1992: Zwei-Zeiten-Observablen, Propagatoren
- Antwort von Giovannetti/Lloyd/Maccone 2015
- Das Uhrenwahl-Problem
- Diese Arbeit entscheidet die Debatte nicht — sie prüft einen Teilaspekt numerisch

---

## Teil III — Eigene Rechnung (18 S. — ist: 21) ← Kern der Arbeit

### 8. Aufbau des Modells (5 S. — ist: 7, bleibt so)
- Zyklische Uhr mit d Zuständen, Energie- und Fourier-Basis
- H_ges = H_Uhr ⊗ 1 + 1 ⊗ H_Sys
- Kommensurabilitätsbedingung −E_j/ω ∈ {0,…,d−1}
- Konditionierung: Definition und Rechenweg
- Konvention Fourier-Vorzeichen (begründen! sonst falsches Vorzeichen in Schrödinger)

### 9. Emergente Dynamik  → ABBILDUNG 1 (4 S. — ist: 5, bleibt so)
- Verlaufszustand, Residuum ‖H_ges|Ψ⟩‖
- Konditionierte Erwartungswerte gegen analytische Lösung
- **Wichtig:** Zirkularität offen ansprechen. Der Fit allein zeigt nichts;
  die Aussage entsteht erst aus Fit UND Residuum zusammen.

### 10. Robustheit gegen Verstimmung  → ABBILDUNG 2 (5 S. — ist: 5)
- Parametrisierung E_1(δ) = −ωm(1+δ)
- Ergebnis: Residuum ~ δ¹, Infidelität ~ δ²
- **Reihenfolge beachten:** Der lineare Exponent ist der Befund.
  Der quadratische folgt fast zwangsläufig daraus, dass die Fidelität
  bei δ=0 ein Maximum hat. Nicht als zwei unabhängige Ergebnisse verkaufen.
- Schluss: keine Feinabstimmung nötig, sanfte Degradierung

### 11. Resonanzstruktur  → ABBILDUNG 3 (4 S. — ist: 4)
- Vorhergesagt: δ = k/m − 1
- Numerisch bestätigt für m = 1, 2, 3
- Gültigkeitsgrenze k ≤ d−1, aus der Numerik gefunden
- **Genauigkeit ehrlich angeben:** "bestätigt bis zur Auflösungsgrenze des Scans"
  (Schrittweite h = 2/399). Die 1e-16 bei m=3 sind ein Gitterartefakt,
  weil 399 durch 3 teilbar ist. NICHT als Präzision berichten.

---

## Teil IV — Einordnung (5 S. — ist: 8)

### 12. Negativbefunde (2 S. — ist: 4, bleibt so)
- Uhr-Ablesewahrscheinlichkeit bleibt exakt gleichverteilt — strukturell,
  nicht numerisch. Im Zweiniveausystem kann diese Größe nichts messen.
  (Präzisiert 2026-07-25: Flachheit gilt allgemein, solange die
  Beinahe-Kern-Vektoren paarweise verschiedene Systemniveaus tragen;
  im Zweiniveaufall Gültigkeitsgrenze m(1+δ) < d, numerisch bestätigt.
  Grenzpunkt ausgenommen — ulp-Fragilität wie 11.4.)
- Infidelität ist d-unabhängig: Die Uhr deckt stets eine Periode ab,
  größeres d verfeinert nur das Raster im selben Zeitfenster.

### 13. Grenzen des Modells (2 S. — ist: 2)
- Endlichdimensional, keine Wechselwirkung Uhr↔System
- Keine Gravitation im Modell — es ist ein Analogon zum Constraint,
  nicht Quantengravitation
- Kein Beitrag zum Uhrenwahl- oder Hilbertraum-Problem

### 14. Ausblick (1 S. — ist: 2, bleibt so)
**Kurz halten.** Ein langes Schlusskapitel mit großen Behauptungen ist
der schnellste Weg, eine solide Arbeit unglaubwürdig zu machen.
Konkrete offene Punkte statt Spekulation:
- Uhr-System-Wechselwirkung
- Systeme mit mehr als zwei Niveaus (Korrektur 2026-07-25: dass C dort
  informativ wird, war ungeprüfte Erwartung und ist nach dem
  strukturellen Argument in Kap. 12 fraglich; als Prüffrage formuliert.
  Testfälle: Entartung, nichtdiagonale Verstimmung, Halbzahl-Niveau,
  das zwei kleinste Eigenwerte stellt)
- Test der Zeitfenster-Hypothese

---

## Anhang
(Ordnung nach erster Erwähnung im Text, Beschluss 2026-07-25;
Anhänge zählen nicht zum Fließtext-Budget. Ist-Umfang: A 2, B 2, C 2, D 2 S.)
- A: Herleitungen zum Qubit (erste Erwähnung 2.1)
- B: Herleitung der Konditionierungsformel (erste Erwähnung 8.4)
- C: Codeverzeichnis, Reproduktionsanleitung
- D: Verzeichnis der Läufe (Verweistabelle Skript ↔ ERGEBNISSE.md ↔
  Kapitel; KEINE Zahlenwerte — Beschluss 2026-07-25 gegen doppelte
  Zahlenführung)

---

## Regeln für den Schreibprozess

1. **Jede Zahl im Text muss aus einem Skript im Repo stammen.**
   Keine aus dem Gedächtnis eingesetzten Werte.
2. **Konjunktiv bei allem, was nicht gerechnet wurde.**
   "legt nahe", nicht "beweist".
3. **Keine Formulierung, die neue Physik andeutet.**
   Die Arbeit reproduziert und testet. Das ist genug.
4. **Zuerst Teil III schreiben**, solange die Rechnungen frisch sind.
   Teil I und II danach — sie sind Kontext und lassen sich leichter
   auf das zuschneiden, was Teil III tatsächlich braucht.
