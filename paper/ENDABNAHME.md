# Endabnahme — Restbestand offener Punkte

Stand: 2026-07-25. Zusammengezogen und entdupliziert aus FORTSCHRITT.md.
Alle Kapitel und Anhänge sind im Rohzustand geschrieben und eingebunden;
Build fehlerfrei (69 S.), Zitat-Abgleich sauber.

Arbeitsreihenfolge und Bündelung: siehe `ABNAHME_ABLAUF.md`.

---

## 0. BLOCKER — Referenzbuild auf dem Zielrechner

| # | Punkt | Stelle |
|---|---|---|
| 0.1 | Build mit vollständiger TeX-Installation erzeugen: `siunitx` und `babel/ngerman` müssen die echten Pakete sein | `main.tex:6` (`babel`), `main.tex:14` (`siunitx`) |

**Warum das zuerst kommt.** Alle bisherigen Builds liefen in einer
Sandbox ohne diese Pakete; `babel/ngerman` wurde durch selbst definierte
`\glqq`/`\grqq` ersetzt, `siunitx` ganz entfernt. Damit stehen unter
Vorbehalt:

- **Silbentrennung** — ohne `ngerman` trennt LaTeX nach englischen
  Mustern; Zeilenumbrüche und damit Absatzlängen ändern sich.
- **Zahlenformatierung** — `siunitx` ist geladen, aber noch nicht
  benutzt; sobald Zahlen darüber gesetzt werden, ändert sich ihre Breite.
- **Alle Seitenumbrüche** — und damit die Position jeder Abbildung und
  Tabelle sowie sämtliche Ist-Seitenzahlen.

Konsequenz: Jeder Korrekturdurchgang am Umbruch, an Abbildungsplatzierung
oder Seitenzahlen *vor* diesem Build ist teilweise verschwendet. Die
Ist-Seitenzahlen in `GLIEDERUNG.md` sind bis dahin vorläufig. Inhaltliche
Arbeit (Punkte 2–5) ist davon nicht betroffen und kann parallel laufen.

---

## 1. Läufe auf dem Zielrechner wiederholen

Alle numerischen Werte im Paper stammen bisher aus der Sandbox-Umgebung
(Python 3.10.12, NumPy 2.2.6), nicht aus der in ERGEBNISSE.md
dokumentierten Zielumgebung (Python 3.14.2).

| # | Kommando | Betrifft | Priorität |
|---|---|---|---|
| 1.1 | `python notebooks/04_residuen.py` | ERGEBNISSE.md, Abschnitt „Notebook 04“ (vorläufig markiert) | mittel — Papertext hängt nicht an den Ziffern |
| 1.2 | `python notebooks/05_resonanz_checks.py` | ERGEBNISSE.md, Abschnitt „Notebook 05“; Falsifikationszählung in kap11, Abschn. „Ergebnis“ | hoch — Zählung 3/3, 5/5, 5/5 wird im Text behauptet |
| 1.3 | `c_scan_partnerlos(d=8, m=3)` aus `notebooks/03_verstimmung.py` | ERGEBNISSE.md, Abschnitt „Notebook 03, Nachtrag“; kap12, Abschn. „Numerischer Test der Grenze“ | hoch — Grenze 5/3 und Rauschboden-Aussage |
| 1.4 | `python notebooks/02_vergleich.py`, `03_verstimmung.py`, `jupyter nbconvert … 01_…ipynb` | Kontrolle, ob die Altwerte in ERGEBNISSE.md reproduzieren | niedrig |

Nach 1.1–1.3: `⚠️ VORLÄUFIG`-Blöcke in ERGEBNISSE.md ersetzen und die
Kommentarzeile `% Zahlen aus ERGEBNISSE.md, Nachtrag c_scan_partnerlos
(Sandbox-Lauf, VORLÄUFIG …)` in `kap12_negativbefunde.tex` (Zeile ~102)
entfernen.

---

## 2. Referenzen mit [PRÜFEN]

| # | Referenz | Was fehlt | Stellen |
|---|---|---|---|
| 2.1 | `LeonMaccone2017` | Heftnummer und Endseite (Startseite 1597 bestätigt) | `main.tex:206`; Fließtext `kap02_zwei_theorien.tex:205`, `kap08_modell.tex:112` |
| 2.2 | `vandeVen1992` | vollständig ungeprüft (vom Autor vorgeschlagen) | `main.tex:131`; Fließtext `kap04_quantisierung.tex:83` (Fußnote) |

Nach Verifikation: `\pruefen` an allen genannten Stellen entfernen.

---

## 3. Inhaltsbehauptungen mit [BELEG]

Referenz existiert und ist verifiziert; die Aussage über ihren **Inhalt**
ist noch nicht am Text der Quelle geprüft.

| # | Stelle | Behauptung über | Frei verfügbar? |
|---|---|---|---|
| 3.1 | `kap06_relationaler_ausweg.tex:47` | PaW 1983: Formulierung über bedingte Wahrscheinlichkeiten | nein (PRD) |
| 3.2 | `kap06_relationaler_ausweg.tex:48` | Wootters 1984: Folgearbeit | nein (IJTP) |
| 3.3 | `kap06_relationaler_ausweg.tex:71` | Rovelli 1991: These unabhängig entwickelt | nein (PRD) |
| 3.4 | `kap06_relationaler_ausweg.tex:75` | Rovelli 1996: Kernthese relationale QM | ja (arXiv) |
| 3.5 | `kap06_relationaler_ausweg.tex:81` | Moreva 2014: Beschreibung des Experiments | ja (arXiv:1310.4691) |
| 3.6 | `kap07_einwaende.tex:22` | Kuchař 1992: Inhalt des Einwands | nein (Proceedings/IJMPD) |
| 3.7 | `kap07_einwaende.tex:45` | GLM 2015: Inhalt der Antwort | ja (arXiv) |
| 3.8 | `kap07_einwaende.tex:58` | GLM 2015: „in derselben Arbeit reformuliert“ + Moreva-Umfeld | ja (arXiv) |
| 3.9 | `kap07_einwaende.tex:81` | Kuchař/Isham: Zuschreibung „multiple choice problem“ | teilweise (Isham: arXiv:gr-qc/9210011) |

Reihenfolge nach Aufwand: zuerst 3.4, 3.5, 3.7, 3.8, 3.9 (frei lesbar),
dann 3.1–3.3, 3.6 (Paywall oder nicht auf arXiv). Bei Nichtverfügbarkeit
Alternative: Aussage auf Sekundärdarstellung umformulieren statt
Originalzuschreibung.

---

## 4. Fehlender Beleg im Text

| # | Stelle | Sache |
|---|---|---|
| 4.1 | `kap02_zwei_theorien.tex:124–127` (`TODO [BELEG]`) | ART-Grundaussage (Feldgleichungen, Metrik ↔ Materie) ohne Quelle; MTW-Zitation wurde entfernt, weil ungelesen. Gelesene ART-Quelle festlegen und zitieren. |

---

## 5. Verifikation weiterer Kapitel-Aussagen (Teil I/II)

Teil III ist durch den Code gedeckt, Teil I/II nicht. Vor Endfassung
gegen selbst gelesene Quellen prüfen:

| # | Kapitel/Abschnitt | Deckung möglich durch | Status |
|---|---|---|---|
| 5.1 | kap05, Abschn. 5.1 (ADM, Constraints, Dirac) | Isham gr-qc/9210011 | frei lesbar |
| 5.2 | kap05, Abschn. 5.2 (Problem der Zeit, drei Varianten) | Isham | frei lesbar |
| 5.3 | kap05, Abschn. 5.3 (Operatorordnung, Superraum-Maß) | Isham | frei lesbar |
| 5.4 | kap05: inhaltliche Zuschreibungen an DeWitt 1967 / Wheeler 1968 | Originale, sonst Isham als Sekundärquelle | Paywall |
| 5.5 | kap07, Abschn. 7.3 (Uhrenwahl-/Vielwahl-Problem) | Isham | frei lesbar |
| 5.6 | kap03 (Kaluza) | arXiv:1803.08616 (engl. Übersetzung) | frei lesbar |
| 5.7 | kap03 (Klein 1926, Z. Phys. + Nature) | Originale oder gelesene Sekundärquelle | Paywall |
| 5.8 | kap04 (’t Hooft/Veltman, Goroff/Sagnotti) | Originale oder gelesenes Review | Paywall |

---

## 6. Redaktionelles

| # | Punkt | Stelle |
|---|---|---|
| 6.1 | ~~Autorname auf der Titelseite prüfen~~ — erledigt 2026-07-25: `Maximilian Groß` | `main.tex:38` |
| 6.2 | Alle 14 Kapitel + Anhänge A–D sind Rohentwürfe; Review durch den Autor steht für Kap. 12 (Verallgemeinerung), 14, 1 und die Anhänge B–D noch aus | — |
| 6.3 | **PDF ist das eigentliche Dokument** (Formeldichte, Nummerierung, Querverweise). Word-Export: *Entscheidung offen*, keine Aufgabe — LaTeX → Word überträgt Formeln, Nummerierung und Querverweise bei dieser Formeldichte schlecht. Bei Bedarf entscheiden, ob ein verlustbehafteter Export (pandoc) genügt oder das PDF ausreicht. | Projektauftrag |
| 6.4 | Vor jeder Endfassung: `python paper/pruefe_zitate.py <build.log>` laufen lassen (prüft \cite ↔ \bibitem, listet Marken, prüft Log; Selbsttest inklusive) | `paper/pruefe_zitate.py` |
| 6.5 | *(verschoben nach Punkt 0.1 — Blocker)* | — |
