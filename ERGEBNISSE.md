# Ergebnisse

Wörtliche numerische Ausgaben der drei Notebooks. Alle Werte durch Ausführung
der Skripte erzeugt (Python 3.14.2, NumPy, Matplotlib). Umgebung: `MPLBACKEND=Agg`.
Keine Interpretation, nur Werte mit Quellenangabe (Skript und Zeile).

Reproduktion:

```bash
python notebooks/02_vergleich.py
python notebooks/03_verstimmung.py
jupyter nbconvert --to notebook --execute notebooks/01_emergente_zeit.ipynb
```

---

## Notebook 01 — `notebooks/01_emergente_zeit.ipynb`

### Verwendete Parameter

| Größe | Wert | Quelle |
|---|---|---|
| Uhrdimension `d` | 16 | `01_emergente_zeit.ipynb`, Code-Zelle 2 (`d = 16`) |
| `omega` | 1.0 | Code-Zelle 2 (`CyclicClock(d=d, omega=1.0)`) |
| `H_sys` | `-(d/2)*I + X` = `-8*I + sigma_x` (Eigenwerte -7, -9) | Code-Zelle 2 |
| `psi_0` | `[1, 0]` (= `|0>_z`) | Code-Zelle 2 (`psi0 = np.array([1, 0], ...)`) |
| Zeitraster | `clock.times()`, 16 Punkte über `T = 2*pi/omega` | Code-Zelle 3 (`t = clock.times()`) |

### Wörtliche Ausgabe

```
Verlaufszustand ist physikalisch (H_ges|Psi>=0): True
```

| Wert | Quelle |
|---|---|
| `Verlaufszustand ist physikalisch (H_ges|Psi>=0): True` | `01_emergente_zeit.ipynb`, Code-Zelle 2 (`print('Verlaufszustand ist physikalisch ...', is_physical_state(psi, h_ges))`) |

Grafik: `paper/figures/01_emergente_zeit.png`

---

## Notebook 02 — `notebooks/02_vergleich.py`

### Verwendete Parameter

| Größe | Wert | Quelle |
|---|---|---|
| Uhrdimension `d` | 24 | `02_vergleich.py:45` (`d = 24`) |
| `omega` | 1.0 | `02_vergleich.py:46` (`omega = 1.0`) |
| `H_sys` | `0.5*omega*Z - 1.5*omega*I` (Eigenwerte -1, -2) | `02_vergleich.py:51` |
| `psi_0` | `[1, 1]/sqrt(2)` (= `|+x>`) | `02_vergleich.py:54` |
| Zeitraster (PaW) | `clock.times()`, 24 Punkte | `02_vergleich.py:65` |
| Referenzkurven | `cos(omega*t)`, `sin(omega*t)` über `linspace(0, t[-1], 400)` | `02_vergleich.py:82` |

### Wörtliche Ausgabe

```
(a) Residuum ||H_ges |Psi>|| = 7.396e-14
(d) Maximale Abweichung <sigma_x>: 8.438e-15
(d) Maximale Abweichung <sigma_y>: 5.662e-15
(d) Maximale Abweichung insgesamt: 8.438e-15
```

| Größe | Wert | Quelle |
|---|---|---|
| (a) Residuum `||H_ges |Psi>||` | `7.396e-14` | `02_vergleich.py:62` |
| (d) Maximale Abweichung `<sigma_x>` | `8.438e-15` | `02_vergleich.py:76` |
| (d) Maximale Abweichung `<sigma_y>` | `5.662e-15` | `02_vergleich.py:77` |
| (d) Maximale Abweichung insgesamt | `8.438e-15` | `02_vergleich.py:78` |

Grafik: `paper/figures/02_vergleich.png`

---

## Notebook 03 — `notebooks/03_verstimmung.py`

### Globale Parameter

| Größe | Wert | Quelle |
|---|---|---|
| `omega` (`OMEGA`) | 1.0 | `03_verstimmung.py:75` |
| `psi_0` (`PSI0`) | `[1, 1]/sqrt(2)` | `03_verstimmung.py:76` |
| `H_sys(delta)` | Eigenwerte `{0, -omega*m*(1+delta)}` | `03_verstimmung.py:85` |

### Teil 1 — Verstimmungs-Scan (logarithmisch)

**Parameter**

| Größe | Wert | Quelle |
|---|---|---|
| Uhrdimension `d` | 8 | `03_verstimmung.py:315` (`d_standard = 8`) |
| `m` | 1 | `03_verstimmung.py:79` (Default `h_sys_of(..., m=1)`) |
| Scanbereich `delta` | `logspace(-4, 0, 60)` (60 Punkte) plus `delta = 0` | `03_verstimmung.py:329` bzw. `:318` |
| Fit-Bereich (Exponent) | `delta <= 1e-2`, Werte `> 1e-13` | `03_verstimmung.py:172`, `:179` |
| `d`-Werte für (B) | `[4, 8, 16, 32]` | `03_verstimmung.py:355` |

**Wörtliche Ausgabe**

```
Sanity-Check bei delta = 0:
  (A) Residuum          = 3.206e-15
  (B) max. Infidelität  = 4.441e-16
  (C) Std der p(t_k)    = 6.939e-18
  -> Assertion erfüllt: alle drei Größen < 1e-12.

Gefittete Exponenten (y ~ delta^p) für kleine delta (d=8):
  (A) Residuum:          p = 0.999   (erwartet ~1, linear)
  (B) Infidelität:       p = 2.000   (erwartet ~2, quadratisch)
  (C) Std der p(t_k):    kein Signal (bleibt ~1e-17 am Rauschboden)
       -> Die Uhr bleibt bei dieser Diagonal-Verstimmung exakt
          gleichverteilt, obwohl die Fidelität (B) bereits zerfällt.
```

| Größe | Wert | Quelle |
|---|---|---|
| Sanity `delta=0` (A) Residuum | `3.206e-15` | `03_verstimmung.py:320` |
| Sanity `delta=0` (B) max. Infidelität | `4.441e-16` | `03_verstimmung.py:321` |
| Sanity `delta=0` (C) Std der `p(t_k)` | `6.939e-18` | `03_verstimmung.py:322` |
| Assertion-Schwelle | `< 1e-12` (erfüllt) | `03_verstimmung.py:323`–`325` |
| Exponent (A) Residuum | `p = 0.999` | `03_verstimmung.py:341` |
| Exponent (B) Infidelität | `p = 2.000` | `03_verstimmung.py:342` |
| Exponent (C) Std der `p(t_k)` | kein Signal (`~1e-17`) | `03_verstimmung.py:348` |

Grafik: `paper/figures/03_verstimmung.png`

### Teil 2 — Resonanzstudie (linear)

**Parameter**

| Größe | Wert | Quelle |
|---|---|---|
| Uhrdimension `d` | 8 | `03_verstimmung.py:389` (`resonance_study(d=d_standard, ...)`) |
| `m`-Werte | `(1, 2, 3)` | `03_verstimmung.py:389` |
| Scanbereich `delta` | `linspace(0, 2, 400)` (400 Punkte) | `03_verstimmung.py:254` |
| Gitterweite | `5.013e-03` | berechnet (`deltas[1]-deltas[0]`), `03_verstimmung.py:291` |
| Vorhersageformel | `delta = k/m - 1`, `k` ganzzahlig, `k <= d-1` | `03_verstimmung.py:201`, `:204` |

**Wörtliche Ausgabe**

```
Resonanzstudie (delta = k/m - 1):
  m=1: vorhergesagt (auflösbar) = [0.000, 1.000, 2.000]
        numerisch gefunden        = [0.000, 1.003, 2.000]
        max. Abweichung           = 2.506e-03 (Gitterweite = 5.013e-03)
  m=2: vorhergesagt (auflösbar) = [0.000, 0.500, 1.000, 1.500, 2.000]
        numerisch gefunden        = [0.000, 0.501, 1.000, 1.499, 2.000]
        max. Abweichung           = 1.253e-03 (Gitterweite = 5.013e-03)
  m=3: vorhergesagt (auflösbar) = [0.000, 0.333, 0.667, 1.000, 1.333]
        numerisch gefunden        = [0.000, 0.333, 0.667, 1.000, 1.333]
        max. Abweichung           = 2.220e-16 (Gitterweite = 5.013e-03)
        ohne Uhr-Partner (k>d-1)  = [1.667, 2.000] -> kein Dip erwartet
```

**m = 1** (Quelle: `03_verstimmung.py:287`–`292`)

| Größe | Wert |
|---|---|
| vorhergesagt (auflösbar) | `[0.000, 1.000, 2.000]` |
| numerisch gefunden | `[0.000, 1.003, 2.000]` |
| max. Abweichung | `2.506e-03` |
| Gitterweite | `5.013e-03` |

**m = 2** (Quelle: `03_verstimmung.py:287`–`292`)

| Größe | Wert |
|---|---|
| vorhergesagt (auflösbar) | `[0.000, 0.500, 1.000, 1.500, 2.000]` |
| numerisch gefunden | `[0.000, 0.501, 1.000, 1.499, 2.000]` |
| max. Abweichung | `1.253e-03` |
| Gitterweite | `5.013e-03` |

**m = 3** (Quelle: `03_verstimmung.py:287`–`294`)

| Größe | Wert |
|---|---|
| vorhergesagt (auflösbar) | `[0.000, 0.333, 0.667, 1.000, 1.333]` |
| numerisch gefunden | `[0.000, 0.333, 0.667, 1.000, 1.333]` |
| max. Abweichung | `2.220e-16` |
| Gitterweite | `5.013e-03` |
| ohne Uhr-Partner (`k>d-1`) | `[1.667, 2.000]` |

Grafik: `paper/figures/03_resonanzen.png`

---

## Notebook 04 — `notebooks/04_residuen.py` (Nachtrag 2026-07-25)

**⚠️ VORLÄUFIG — auf dem Zielrechner neu erzeugen.** Die folgenden Werte
stammen aus einer anderen Umgebung (Linux-Sandbox, Python 3.10.12,
NumPy 2.2.6) als der Rest dieser Datei (Python 3.14.2). Kontrollbefund:
Dieselbe Rechnung liefert dort für das Lauf-2-Residuum `7.421e-14` statt
der oben dokumentierten `7.396e-14` (Abweichung in der dritten Stelle,
BLAS-/Versionsabhängig). Konsequenz für den Text der Arbeit: Größen am
Rundungsboden sind nur größenordnungsmäßig reproduzierbar und werden im
Paper nur so berichtet (Beschluss 2026-07-25); die wörtlichen Ausgaben
hier bleiben als Quelldaten unverändert stehen. Vor Endfassung der Arbeit:
`python notebooks/04_residuen.py` auf dem Zielrechner ausführen und diese
Tabelle sowie die markierten Zahlen in `paper/kap09_emergente_dynamik.tex`
ersetzen.

### Wörtliche Ausgabe (Sandbox-Lauf)

```
Maschinenepsilon (float64): 2.220e-16

Lauf 1 (Notebook 01) (d = 16):
  Residuum  ||H_ges |Psi>||            = 1.138e-14
  Spektralnorm ||H_ges||_op            = 9.000
  relatives Residuum                   = 1.265e-15
  relatives Residuum / Maschineneps    = 5.70

Lauf 2 (Notebook 02) (d = 24):
  Residuum  ||H_ges |Psi>||            = 7.421e-14
  Spektralnorm ||H_ges||_op            = 22.000
  relatives Residuum                   = 3.373e-15
  relatives Residuum / Maschineneps    = 15.19
```

| Größe | Wert | Quelle |
|---|---|---|
| Lauf 1: Residuum | `1.138e-14` (vorläufig) | `04_residuen.py`, Funktion `analysiere` |
| Lauf 1: Spektralnorm `\|\|H_ges\|\|_op` | `9.000` (exakt: max EW-Betrag, strukturell 9ω) | `04_residuen.py` |
| Lauf 1: relatives Residuum | `1.265e-15` ≈ 5.70 · eps (vorläufig) | `04_residuen.py` |
| Lauf 2: Spektralnorm `\|\|H_ges\|\|_op` | `22.000` (exakt: strukturell 22ω) | `04_residuen.py` |
| Lauf 2: relatives Residuum | `3.373e-15` ≈ 15.19 · eps (vorläufig) | `04_residuen.py` |
| Toleranz in `is_physical_state` | `1e-9` (Default-Argument) | `src/paw_zeit/constraint.py:98` |

---

## Notebook 05 — `notebooks/05_resonanz_checks.py` (Nachtrag 2026-07-25)

**⚠️ Gleiche Sandbox-Umgebung wie Notebook 04** (Python 3.10.12,
NumPy 2.2.6). Befund (1) ist ulp-abhängig und damit ausdrücklich NICHT
umgebungsstabil — das ist hier der Punkt, nicht ein Mangel. Befund (2)
(Zählung der Dips) ist strukturell und sollte umgebungsunabhängig sein;
zur Sicherheit auf dem Zielrechner wiederholen.

### (1) Clustering-Diagnose (Auszug, wörtlich)

```
m = 1:
  delta = 1.000: mittig zwischen 199 und 200; ... Differenz = -2.220e-16; bitgenau gleich: False
m = 2:
  delta = 0.500: mittig zwischen 99 und 100; ... Differenz = -3.797e-04; bitgenau gleich: False
  delta = 1.000: mittig zwischen 199 und 200; ... Differenz = +0.000e+00; bitgenau gleich: True
m = 3:
  delta = 0.333: mittig zwischen 66 und 67; ... Differenz = -2.220e-16; bitgenau gleich: False
  delta = 1.000: mittig zwischen 199 und 200; ... Differenz = +0.000e+00; bitgenau gleich: True
```

Interpretation (belegt durch Code `03_verstimmung.py`, Funktion
`find_infidelity_minima`): Clustering zweier Nachbarpunkte erfordert
bitgenaue Gleichheit (`<=`-Bedingung, keine Toleranz). In der Sandbox
clustert δ = 1/3 (m = 3) daher NICHT (1 ulp Differenz) und der Dip wird
bei 0,336 gefunden — im Widerspruch zur oben dokumentierten Ausgabe des
Zielrechners (`0.333`, max. Abweichung `2.220e-16`). Die dritte Quelle
der scheinbaren m=3-Exaktheit ist also umgebungsabhängiges ulp-Rauschen;
`2.220e-16` ist keine Genauigkeit des Scans.

### (2) Falsifikationsprüfung (wörtlich)

```
  m = 1: 3 Dips gefunden, 3 auflösbare Resonanzen vorhergesagt, falsch-positive Dips: 0
  m = 2: 5 Dips gefunden, 5 auflösbare Resonanzen vorhergesagt, falsch-positive Dips: 0
  m = 3: 5 Dips gefunden, 5 auflösbare Resonanzen vorhergesagt, falsch-positive Dips: 0
```

Kriterium: falsch-positiv = lokales Minimum unter Schwelle 1e-2, weiter
als h/2 + 1e-9 von jeder auflösbaren Vorhersage entfernt (Toleranz für
den Randfall "mittige Resonanz, am Nachbarpunkt detektiert", im Skript
begründet).

---

## Notebook 03, Nachtrag — `c_scan_partnerlos()` (2026-07-25)

**⚠️ Sandbox-Lauf** (Python 3.10.12, NumPy 2.2.6) — auf dem Zielrechner
wiederholen: `python -c "..."` bzw. Funktion `c_scan_partnerlos(d=8, m=3)`
in `03_verstimmung.py` (neu). Scan von Größe (C) über
`linspace(0, 2, 400)` plus exakte Kandidatenpunkte 4/3, 5/3, 2.

### Wörtliche Ausgabe

```
(C)-Scan (m = 3, d = 8, Schwelle 1e-12):
  Partner-Grenze m(1+delta) = d-1  ->  delta = 1.333333
  Punkte über Schwelle: 67 von 402
    Bereich: delta in [1.669173, 2.000000]  (max Std = 8.839e-02)
  (C) bei delta = 1.333333: 4.907e-18
  (C) bei delta = 1.666667: 4.907e-18
  (C) bei delta = 2.000000: 8.839e-02
```

### Befund (Interpretation im Chat vom 2026-07-25, noch nicht im Paper)

1. (C) tritt aus dem Rauschboden — Signal bis ~9e-2, also ~16
   Größenordnungen über dem Boden. Die Blindheit von (C) ist demnach
   tatsächlich an eine Partner-Bedingung geknüpft (Richtung bestätigt).
2. ABER: nicht nur an zwei Punkten, sondern auf dem ganzen Intervall
   (5/3, 2]. Und die Grenze liegt NICHT bei der Kap.-11-Gültigkeitsgrenze
   δ = 4/3 (k = m(1+δ) ≤ d−1), sondern bei δ = d/m − 1 = 5/3: Zwischen
   4/3 und 5/3 bleibt (C) numerisch flach.
   Erklärung: Flachheit verlangt nur, dass der zweitkleinste |Eigenwert|
   aus der E_1-Familie stammt. Deren bestes Uhr-Niveau ist n = d−1 = 7
   mit |ω(7 − m(1+δ))| < ω solange m(1+δ) < d — ein GANZZAHLIGER
   Partner ist dafür nicht nötig. Erst ab m(1+δ) ≥ d gewinnt die
   E₀-Familie (n = 1, Eigenwert ω), beide Beinahe-Kern-Vektoren tragen
   dasselbe Systemniveau, der Kreuzterm überlebt.
3. Am Grenzpunkt δ = 5/3 exakt: flach in dieser Umgebung (4.9e-18) —
   dort sind |−ω| (E_1) und |+ω| (E_0) betragsgleich, die Auswahl der
   argsort-Reihenfolge entscheidet; vermutlich ulp-/umgebungsabhängig
   (gleiche Fragilitätsklasse wie das Clustering in Notebook 05).


| Datei | Erzeugendes Skript |
|---|---|
| `paper/figures/01_emergente_zeit.png` | `notebooks/01_emergente_zeit.ipynb`, Code-Zelle 3 |
| `paper/figures/02_vergleich.png` | `notebooks/02_vergleich.py:101` (`fig.savefig`) |
| `paper/figures/03_verstimmung.png` | `notebooks/03_verstimmung.py:385` (`fig.savefig`) |
| `paper/figures/03_resonanzen.png` | `notebooks/03_verstimmung.py:310` (`fig.savefig`) |
