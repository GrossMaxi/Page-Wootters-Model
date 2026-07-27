# Fortschritt

> **Offene Punkte stehen ab 2026-07-25 gesammelt in `ENDABNAHME.md`
> (nach Gruppen) und `ABNAHME_ABLAUF.md` (nach Arbeitsreihenfolge).**
> Diese Datei bleibt das chronologische Protokoll.

## 2026-07-25 (später) — Blocker, Ablaufplan, Word-Entscheidung

1. **ENDABNAHME.md umsortiert:** Der Referenzbuild mit echtem
   `siunitx`/`babel-ngerman` ist jetzt Punkt **0.1 (BLOCKER)** mit
   Begründung (Silbentrennung, Zahlenformatierung, alle Seitenumbrüche
   unter Vorbehalt; Korrekturen am Umbruch vorher teils verschwendet).
   Alter Punkt 6.5 verweist dorthin. Vermerk auch in GLIEDERUNG.md:
   Ist-Seitenzahlen ausdrücklich als VORLÄUFIG markiert.
2. **Neu: `ABNAHME_ABLAUF.md`** — sieben Sitzungen (S1–S7) in
   Arbeitsreihenfolge, mit Bündelung (S3: Isham deckt 5.1, 5.2, 5.3,
   5.5, 3.9 teilweise und 5.4 als Sekundärquelle; S4: GLM deckt 3.7+3.8,
   Moreva 3.5, Rovelli 1996 3.4), Dauerabschätzung und Spalte
   „erledigt am“.
3. **Alternativformulierungen** für die Paywall-Stellen als Vorschläge
   (V1–V4) in ABNAHME_ABLAUF.md, NICHT eingebaut: Wootters 1984
   (streichen oder „siehe etwa“), Rovelli 1991 (Inhalt auf Rovelli 1996
   stützen), Kuchař 1992 (Darstellung als von GLM referiert
   kennzeichnen). PaW 1983 ausdrücklich ausgenommen — Original wird
   selbst gelesen.
4. **Word-Export:** von Aufgabe zu „Entscheidung offen“ herabgestuft
   (ENDABNAHME 6.3); PDF ist als das eigentliche Dokument vermerkt.

## 2026-07-25 — Budgetentscheidung, Entduplizierung, ENDABNAHME.md

**Budget:** Beschluss — Anhänge zählen nicht zum Fließtext-Budget,
Fließtext (51 S.) liegt im Rahmen, es wird NICHT gekürzt; Kap. 8, 9,
12, 14 bleiben unverändert. GLIEDERUNG.md: alle Seitenangaben um den
Ist-Stand ergänzt ("N S. — ist: M"), Budget-Vorspann mit Notiz, dass
die ursprünglichen Werte Schätzungen vor Entstehen der Arbeit waren.

**Zwei Änderungen wegen Duplikation (nicht wegen Platz):**
1. Anhang D auf Verweistabelle reduziert (Skript ↔ ERGEBNISSE.md-
   Abschnitt ↔ auswertendes Kapitel), KEINE Zahlenwerte mehr;
   Titel jetzt "Verzeichnis der Läufe". Begründung im Kopfkommentar
   und im Anhangtext: doppelte Zahlenführung divergiert, sobald ein
   Lauf wiederholt wird — und die Zielrechner-Läufe stehen aus.
   Umfang 6 → 2 S.
2. Schrittweise Herleitung des Rechenwegs von 8.4 nach Anhang B.1
   verschoben (dort jetzt: Entwicklung in der Produktbasis →
   Anwendung von ⟨t_k|⊗1 → Komponentenform → reshape-Umbenennung).
   In 8.4 bleiben Reshape-Formel, Kronecker-Konvention und der
   Verweis auf Abschn. 2.1; Kapitel bleibt allein lesbar. Verweise in
   beide Richtungen gesetzt.
3. Drei-Grenzen-Absatz in 12.1 als Tabelle (tab:drei-grenzen):
   Spalten Bedingung / gilt wenn / regelt / Kapitel; im Fließtext nur
   noch der Hinweis auf Ganzzahligkeit und das eine Uhrquant.

**Neu: `paper/ENDABNAHME.md`** — Restbestand offener Punkte,
entdupliziert, jeder Punkt mit Datei und Stelle: Zielrechner-Läufe
(4), [PRÜFEN] (2), [BELEG] (9), TODO in 2.2 (1), Verifikation Teil
I/II (8), Redaktionelles (5).

Build: fehlerfrei, 69 S. (vorher 70), Abgleich sauber.


## SEITENBUDGET — Stand 2026-07-25 (nur Bericht, nicht gekürzt)

Gemessen aus dem .toc des aktuellen Builds (70 S. gesamt inkl.
Titel/Verzeichnis/Literatur; Budget lt. GLIEDERUNG: 55 S.).

| Kap. | Budget | Ist | Delta |
|---|---|---|---|
| 1 Einleitung | 3 | 3 | 0 |
| 2 Zwei Theorien (+2.1 Notation) | 5 | 4 | −1 |
| 3 Kaluza-Klein | 3 (rev.) | 3 | 0 |
| 4 Quantisierung | 5 | 3 | −2 |
| **Teil I** | **16 (rev.)** | **13** | **−3** |
| 5 Wheeler-DeWitt | 5 | 3 | −2 |
| 6 Relationaler Ausweg | 5 | 3 | −2 |
| 7 Einwände | 4 | 3 | −1 |
| **Teil II** | **14** | **9** | **−5** |
| 8 Modell | 5 | 7 | **+2** |
| 9 Emergente Dynamik | 4 | 5 | **+1** |
| 10 Verstimmung | 5 | 5 | 0 |
| 11 Resonanzen | 4 | 4 | 0 |
| **Teil III** | **18** | **21** | **+3** |
| 12 Negativbefunde | 2 | 4 | **+2** |
| 13 Grenzen | 2 | 2 | 0 |
| 14 Ausblick | 1 | 2 | **+1** |
| **Teil IV** | **5** | **8** | **+3** |
| Anhänge A–D | — | 12 | — |

**Fazit:** Fließtext Kap. 1–14 = 51 S., also innerhalb der 55 S.;
Überschreitung auf 70 S. entsteht durch Anhänge (12 S.) und
Frontmatter/Literatur (7 S.). Ob Anhänge ins Budget zählen, ist in
GLIEDERUNG.md nicht geregelt — Entscheidung des Autors nötig.

**Wo zu kürzen wäre, falls nötig (Vorschläge, nicht ausgeführt):**
1. Anhang D (6 S.): mit Abstand der größte Block; die Tabellen
   duplizieren ERGEBNISSE.md. Radikalste Option: auf eine
   Verweistabelle + Repo-Referenz eindampfen (−4 bis −5 S.).
2. Kap. 8 (+2): 8.1 Zeitbasis/Minuszeichen und 8.4 Rechenweg
   überschneiden sich mit Anhang B — der Reshape-Rechenweg könnte
   ganz nach B wandern (−1 S.).
3. Kap. 12 (+2): Der Abschnitt 12.1 ist nach dem Umbau der längste
   des Kapitels; der Drei-Grenzen-Absatz ließe sich auf eine
   Fußnote/Tabelle verdichten (−0,5 bis −1 S.).
4. Kap. 9 (+1): Die zweite Abbildung (Lauf 1) kostet etwa eine halbe
   Seite; Lauf 1 wäre auch rein textlich darstellbar — würde aber den
   in der letzten Runde beschlossenen Basistest visuell schwächen.
5. Kap. 14 (+1): liegt bei 2 S. statt 1; der dritte Kandidat
   (Halbzahl-Fall) ist der längste Absatz, ließe sich straffen.

Reserven in Teil I/II (−8 S. zusammen) sind KEINE echten Reserven:
Die Kapitel sind kürzer, weil sie schlank gehalten wurden, nicht weil
Platz fehlt.


## 2026-07-25 — Verallgemeinerung 12.1, Kap. 14/1, Anhänge B–D, Budget

**(1) Kap. 12.1 verallgemeinert:** Gl. (12.1) jetzt als Summe über
beliebig viele Niveaus; Bedingung = "aufspannende Produktzustände
tragen paarweise verschiedene Systemniveaus" (Kreuzterme fallen wegen
⟨E_a|E_b⟩ = δ_ab). Grenze m(1+δ) < d ausdrücklich als Ausprägung im
Zweiniveaufall ausgewiesen (verletzt ⟺ beide kleinsten EW aus der
E_0-Familie = partnerloser Bereich). Schlussabsatz entsprechend
umformuliert.

**(2) Kap. 14:** dritter Kandidat aufgenommen — Halbzahl-Niveau
E_j ≈ −(n+½)ω stellt mit ±ω/2 zwei der kleinsten Eigenwerte; bei
3-dim. Beinahe-Kern zwei Vektoren vom selben Niveau ⇒ (C) nicht-flach,
ohne Entartung/nichtdiagonale Störung; im Zweiniveausystem
unerreichbar (E_0 = 0 stellt immer die exakte Null). Als schärfster
Testfall der allgemeinen Bedingung markiert.

**(3) Kap. 1:** Methodik-Satz ergänzt (jede Zahl auf Physik vs.
Artefakt prüfen, Artefakte dokumentieren statt glätten) — ohne
Aufzählung der vier Klassen.

**(4) Kap. 1 + gesamtes paper/:** alle hart kodierten Anhang-Buchstaben
(9 Stellen in kap08/09/11/12) und Kapitelnummern (kap05: "Kapitel 2–4")
auf \ref umgestellt; Prüflauf über *.tex meldet KEINE Hardcodes mehr
(weder Anhang~X noch "Kapitel N" noch "Abschnitt N"). Zahlenangabe in
Kap. 1 zu Kap. 14 entfernt ("nennt konkrete offene Punkte") — kann
nicht mehr veralten; Kap. 14 selbst sagt "einige".

**GLIEDERUNG.md:** Kap.-12-Eintrag präzisiert; Kap.-14-Erwartung
"dort wird C informativ" als ungeprüft markiert und durch Prüffrage
mit drei Testfällen ersetzt.

**Anhänge B–D geschrieben und eingebunden:**
- B: Herleitung der Konditionierungsformel (B.1 Reshape/partielles
  Skalarprodukt exakt, B.2 Verlaufszustand → Schrödinger-Entwicklung).
- C: Codeverzeichnis (4 Module + 5 Notebooks/Skripte + tests) und
  Reproduktionskommandos; Hinweis auf Umgebungsabhängigkeit.
- D: vollständige Parameterlisten aller Läufe (D.1–D.6), Werte
  wörtlich aus ERGEBNISSE.md.

Build: fehlerfrei, 70 S., Abgleich sauber.


## 2026-07-25 — Kap. 12 umgebaut (korrigierte Grenze), Kap. 14 + Kap. 1

**Stabilitätsprüfung (Vorgabe 3, vor dem Umbau):** Im nicht-flachen
Bereich abseits des Grenzpunkts KEINE Tie-Break-Effekte: Abstand
zwischen 2. und 3. betragskleinstem Eigenwert wächst linear (0,1ω–1ω,
weit über ulp); (C) unter δ ± 1e-9 exakt stabil (rel. Streuung 0);
selbst bei 5/3 + 1e-8 stabil. Fragil ist NUR das ulp-Fenster um den
Grenzpunkt selbst. Auffällig: (C) ist im ganzen Bereich konstant
(~8,8e-2 ≈ 1/(d·√2)) — Folge der Minimum-Norm-Konvention von lstsq bei
rang-defizientem M; deshalb steht im Text, der konkrete Wert sei
konventionsabhängig, robust nur das Nichtverschwinden.

**Kap. 12.1 umgebaut** (Abschnittstitel jetzt "…: eine Blindheit mit
Gültigkeitsgrenze"):
- Präzisierung "aufgespannt" + Entartungs-Klammer (eigh-Freiheit).
- Physikalische Lesart vorangestellt: |E_1| < d·ω = Systemenergie im
  Energiebereich der Uhr (Gl. eq:flachheitsgrenze); Algebra
  (E_0-/E_1-Familie) als Beleg. Resonanzpunkte ausdrücklich INNERHALB
  der Gültigkeit (Sanity δ=0 als Beispiel).
- Drei-Grenzen-Absatz in schärfster Form: Kap. 8 |E_j| ≤ (d−1)ω +
  ganzzahlig (exakter Kern) / Kap. 11 k ≤ d−1 (Dips) / Flachheit
  |E_1| < dω, ein Uhrquant darüber, ohne Ganzzahligkeit.
- Numerischer Test: Rauschboden ~1e-18 bis zur Grenze (ausdrücklich
  auch in (4/3, 5/3)), Signal rund 1e-1 auf (5/3, 2];
  Grenzpunkt 5/3 ausgenommen (argsort/ulp, gleicher Ton + Verweis auf
  11.4); Kap.-10-Scan unberührt (m(1+δ) ≤ 2 < 8). Werte
  größenordnungsmäßig; Sandbox-VORLÄUFIG-Kommentar im Quelltext.
- Überinterpretation ausgeschlossen (Vorgabe 3): oberhalb der Grenze
  existiert kein Beinahe-Kern mit Schrödinger-Geschichte mehr (Infid.
  O(1)) — "(C) wird messbar, wo nichts mehr zu messen ist"; Bedingung
  deckt gesamten Arbeitsbereich; Negativbefund bleibt, präzise statt
  pauschal.

**Kap. 14 (`kap14_ausblick.tex`, kurz):** drei konkrete Punkte
(Wechselwirkung; Mehr-Niveau-Frage — ABWEICHUNG von GLIEDERUNG: "dort
wird C informativ" ist nach Kap.-12-Argument nicht mehr haltbar, als
Prüffrage formuliert, im Chat gemeldet; Zeitfenster-Test mit konkretem
Testdesign-Hinweis). Keine Spekulation.

**Kap. 1 (`kap01_einleitung.tex`):** Fragestellung; verbindliche
Einordnung (Reproduktion + Robustheitsstudien, kein Anspruch auf neue
Physik — als Programm formuliert); Rollen-Satz Teil I/II (Beschluss);
Aufbau mit \ref auf alle Kapitel. Alle 14 Kapitel + Anhang A jetzt
eingebunden; setcounter-Provisorien entfernt.

Build: fehlerfrei, 60 S. Abgleich sauber (Selbsttest bestanden).

**Offen:** Review Kap. 12 (Umbau), 14, 1 durch den Autor;
c_scan_partnerlos + 04/05 auf Zielrechner; Anhänge B–D; [BELEG]-Liste;
LeonMaccone/vandeVen-Verifikation; Seitenbudget-Kontrolle (60 S. inkl.
Verzeichnisse bei Budget 55 — nach Reviews prüfen); Export PDF/Word.


## 2026-07-25 — (C)-Scan gelaufen; Kap.-12-Umbau ZURÜCKGESTELLT

Test der korrigierten Gültigkeitsbedingung (Auftrag vom Autor):
`c_scan_partnerlos(d=8, m=3)` neu in `03_verstimmung.py`, Ergebnis als
Nachtrag in ERGEBNISSE.md. Befund: Richtung bestätigt ((C) verlässt den
Rauschboden im partnerlosen Bereich, Signal ~9e-2), aber (a) auf dem
ganzen Intervall (5/3, 2], nicht nur an zwei Punkten, und (b) Grenze
bei δ = d/m − 1 = 5/3, NICHT bei der Kap.-11-Grenze δ = 4/3 — zwischen
4/3 und 5/3 bleibt (C) flach, weil Flachheit nur ein Uhr-Niveau in
Reichweite < ω verlangt (n = d−1), keinen ganzzahligen Partner.
Grenzpunkt 5/3 selbst: flach per argsort-Tie-Break, vermutlich
umgebungsabhängig. Kapitel 12 UNVERÄNDERT (Protokoll: erst verstehen,
dann schreiben); Kap. 1/14 warten. Entscheidung des Autors steht aus.


## 2026-07-25 — Kap.-6/7-Korrekturen + Kap. 12/13 (Rohentwürfe)

**(1) Namenszuschreibungen entfernt:** Der Name stammte aus dem
Benutzerprofil der Arbeitsumgebung (Kontoname) und wurde unzulässig als
Anforderungs-Urheber in Kommentare übernommen. Alle Vorkommen in
Kopfkommentaren (7 tex-Dateien) und FORTSCHRITT.md durch neutrale
Formulierungen ersetzt ("Beschluss vom …", "Autor"). Einzige
verbleibende Stelle: \author{...} auf der Titelseite (main.tex:38) —
dort gehört der Name hin; bei Bedarf ändern.

**(2) Abschnitt 6.3:** Einwand "lokaler vs. globaler Constraint" als
eigener Absatz ergänzt (eine Bedingung pro Raumpunkt + Diffeo-
Constraints vs. ein globaler Constraint; daraus Operatorordnung,
Constraint-Algebra, Superraum — prinzipiell unsichtbar für das
Modell). Steht als echte Einschränkung am Abschnittsende, ohne
Entkräftung; Verweis auf Kap. 13.

**(3) [BELEG]-Marken (neuer Marker \beleg, orange):** für
Inhaltsbehauptungen über verifizierte, aber ungelesene Quellen.
Wootters-Satz zu "in einer Folgearbeit weiterverfolgt" entschärft;
PaW-Volltitel im Kap.-6-Intro ergänzt. Liste der markierten Stellen:
- kap06:47 PageWootters1983 (Formulierung über bedingte W.)
- kap06:48 Wootters1984 (Folgearbeit)
- kap06:71 Rovelli1991 (These unabhängig entwickelt)
- kap06:75 Rovelli1996 (Kernthese relationale QM)
- kap06:81 Moreva2014 (Beschreibung des Experiments)
- kap07:22 Kuchar1992 (Inhalt des Einwands)
- kap07:45 GLM2015 (Inhalt der Antwort)
- kap07:58 GLM2015/Moreva ("in derselben Arbeit reformuliert" + Umfeld)
- kap07:81 Kuchar1992+Isham1993 (Zuschreibung "multiple choice")
Auflösung: beim Lesen der Quellen (s. Belegstand-Liste unten) Marke
entfernen oder Aussage korrigieren.

**(4) pruefe_zitate.py gehärtet:** erkennt \cite/\citep/\citet (+Stern,
bis zu 2 optionale Argumente); Kommentare ab erstem nicht-escaptem %
abgeschnitten; listet jetzt auch \beleg; eingebauter Selbsttest
(A, B mit [S. 5], C via citep gefunden; auskommentierte D/E nicht;
F nach escaptem \% gefunden) läuft bei jedem Aufruf und bricht bei
Regex-Regression ab.

**Kap. 12 (`kap12_negativbefunde.tex`):** (a) Gleichverteilung
STRUKTURELL gezeigt (Beinahe-Kern = Produktzustände bei diagonalem
H_sys; Orthogonalität + flache DFT-Beträge ⇒ p(t_k) = 1/d exakt,
Gl. eq:flache-verteilung; Gültigkeitsbedingung "abseits der
Resonanzen" genannt) — Konsequenz: (C) kann im Zweiniveausystem nichts
messen; ~1e-17 ist Rundungsfehler einer identischen Null. (b)
d-Unabhängigkeit der Infidelität (Kurven d = 4–32 deckungsgleich);
Zeitfenster-Deutung ausdrücklich als HYPOTHESE markiert, nicht
getestet, Verweis Kap. 14.

**Kap. 13 (`kap13_grenzen.tex`):** Modellgrenzen (endlichdim.,
wechselwirkungsfrei/ideale Uhr, nur Qubit mit Rückverweis auf den
strukturellen Blindfleck), keine Gravitation (global vs. lokal,
Rückverweis 6.3 + 5.3, explizit: Ergebnisse tragen nicht zur Frage, ob
die Constraint-Struktur die QG richtig beschreibt), unberührte
Probleme (Uhrenwahl, Hilbertraum — umgangen, nicht beantwortet).
Kein Selbstwiderruf: Rechtfertigung aus 6.3 bleibt stehen.

**Verweise:** Alle "Kapitel 12/13" jetzt \ref{kap:negativbefunde}/
\ref{kap:grenzen} (kap05–kap10 umgestellt); "Kapitel 14" bleibt
hardcodiert bis Kap. 14 existiert.

Build: fehlerfrei, 56 S. Abgleich: sauber (Marken exakt = 2×
LeonMaccone2017, 1× vandeVen1992, 9× \beleg).

**Nächster Schritt:** Kap. 12 + 13 liegen dem Autor zum Gegenlesen vor;
danach Kap. 14 (kurz!), dann Kap. 1, dann Anhänge B–D.


## WIEDERHOLBARE PRÜFUNG vor jeder Endfassung: Zitations-Abgleich

`python paper/pruefe_zitate.py [build.log]` prüft: (1) jeder \cite hat
einen \bibitem, (2) jeder \bibitem wird zitiert, (3) Liste der
verbliebenen \pruefen-Marken, (4) Log auf "Citation ... undefined" /
"There were undefined references". Exit-Code 1 bei Fehlern.
Grund: LaTeX meldet fehlende Einträge nur als [?] im PDF —
"Build fehlerfrei" ist KEIN Nachweis.

## 2026-07-25 — Inline-[PRÜFEN] bereinigt, Kap.-4-Übergang entschärft

**(1) Inline-Marken:** 19 \cite{...}\pruefen auf 12 verifizierten
Schlüsseln entfernt (des Autors Zählung 14; zusätzlich Pauli1933 in
kap02 und Mehrfachvorkommen auf einer Zeile). Kopfkommentare in
kap02–kap07 aktualisiert (behaupteten ungeprüfte Referenzen).
Abgleich-Ergebnis (pruefe_zitate.py + Build-Log):
- \cite ohne \bibitem: KEINE (auch kein Sakurai/MTW-Rest im Text).
- \bibitem ohne Zitat: KEINE.
- Verbleibende \pruefen: exakt LeonMaccone2017 (kap02:205, kap08:112),
  vandeVen1992 (kap04:83) + deren Bibliografie-Einträge — wie gewollt.
- Log: keine undefinierten Zitate/Referenzen.

**(2) Kap. 4, Übergang:** "muss nichtperturbativ und hintergrund-
unabhängig ansetzen" ersetzt durch: mehrere Antworten auf denselben
Befund (Stringtheorie: behält Hintergrund; Asymptotic Safety:
nichtperturbativ, feldtheoretisch — beide rein einordnend, ohne neue
Referenzen); kanonische Route gewählt, WEIL dort Constraint-Form und
Problem der Zeit entstehen. Übergang 4→5 laut Autor ansonsten fix.

Build: fehlerfrei, 51 S.

**Nächster Schritt:** Kap. 6 + 7 liegen dem Autor zum Gegenlesen vor.


## 2026-07-25 — Anhangordnung, Referenzen Kap. 3/4, zwei Präzisierungen

**Anhänge (Beschluss: Ordnung nach erster Erwähnung):**
A Qubit (2.1) — Datei umbenannt in `anhangA_qubit.tex`;
B Konditionierungsformel (8.4); C Code/Repro; D Parameterlisten.
Alle hardcodierten Anhang-Buchstaben in kap08/09/11 umgestellt
(Konditionierung A→B, Code B→C); GLIEDERUNG.md aktualisiert;
main.tex-Platzhalter umbenannt.

**Referenzen:** Kaluza1921 (+ freie Übersetzung arXiv:1803.08616),
Klein1926 (37(12), 895–906, DOI), tHooftVeltman1974 (A20, 69–94),
GoroffSagnotti1986 (B266, 709–736 + Kurzmitteilung PLB 160, 81–86
(1985)) — alle verifiziert, \pruefen entfernt. NEU: KleinNature1926
(verifiziert, zitiert in 3.2 bei der Ladungsquantisierung);
vandeVen1992 [PRÜFEN] (vom Autor vorgeschlagen, noch nicht geprüft),
als Fußnote in 4.3.

**Präzisierungen:**
1. Kap. 3.1: Beide Jahreszahlen ausdrücklich benannt (Manuskript April
   1919 an Einstein, Vorlage bei der Akademie, Veröffentlichung 1921).
2. Kap. 4.3: Fehlender Satz ergänzt — reine Gravitation ist in einer
   Schleife auf der Massenschale endlich; erst dadurch wird
   verständlich, warum Goroff/Sagnottis Zwei-Schleifen-Rechnung nötig
   war. Van-de-Ven-Bestätigung als Fußnote.

**Belegstand-Update:** Kaluza1921 wandert in Kategorie A ("vom Autor
selbst lesbar") via arXiv:1803.08616 — s. Liste unten (dort geändert).

Build: fehlerfrei, 51 S.

**Nächster Schritt:** Kap. 3 + 4 liegen dem Autor GEMEINSAM zur Durchsicht
vor (kritische Stelle: Übergang 4 → 5).


## 2026-07-25 — Kap. 2 Korrekturen, Anhang C, Kap. 3+4 (Rohentwürfe), Belegstand

**Kap.-2-Runde (4 Punkte + Rückfrage-Folge):**
1. Pauli 1933 verifiziert und vervollständigt (2. Aufl., Bd. XXIV/1,
   S. 83–272, drei Nachdrucke), \pruefen entfernt. Bewusst KEINE
   Fußnoten-Seitenzahl (ausgabenabhängig).
2. León/Maccone: [PRÜFEN] bleibt (nur Startseite bestätigt).
   Sakurai + MTW: NICHT benutzt → Zitationen entfernt, Einträge aus
   Bibliografie genommen (Kommentar dort). Lehrbuchhinweis in 2.1 jetzt
   Leseempfehlung ohne Zitation. ART-Aussage in 2.2 trägt
   TODO [BELEG]-Kommentar.
3. 2.4 ergänzt: Fußnoten-Status des Pauli-Arguments, Strenge-Debatte
   (Selbstadjungiertheit, Definitionsbereiche) mit Verweis
   LeonMaccone2017; zyklische Uhr als naheliegender Einwand statt
   Schlupfloch gerahmt.
4. Ω → Ω_R (Rabi) in 2.1, einziges Vorkommen im paper/; ω explizit für
   die Uhr reserviert.

**Anhang C (`anhangC_qubit.tex`):** Herleitungen zum Qubit (Präzession,
Rabi, Identitätsverschiebung; je Eigenzerlegung + Einsetzen), jeweils
mit Verweis auf die numerische Bestätigung (Notebooks 01/02, Kap. 9).
2.1 verweist dorthin statt auf ein Lehrbuch.
⚠️ KOLLISION: GLIEDERUNG sieht Anhang C = Parameterlisten vor.
Vorschlag: Parameterlisten → Anhang D. Von Autor zu bestätigen.
(main.tex erzwingt Buchstabe C via setcounter, solange A/B fehlen.)

**Kap. 3 (`kap03_kaluza_klein.tex`, ~3 S. wie beschlossen):** Kaluza
(15 = 10+4+1, Maxwell aus 5D, Zylinderbedingung), Klein
(Kompaktifizierung, quantisierter Impuls = Ladung), Scheitern
(Skalarfeld/Moduli, Massenskala ~ Planck, Näherungscharakter),
Schlusssatz wie gefordert: klassische Vereinheitlichung berührt das
Quantisierungsproblem nicht. Referenzen NEU [PRÜFEN]: Kaluza1921
(Seitenangabe unsicher; "1919 eingereicht/1921 erschienen" vermerkt),
Klein1926 (Z. Phys. 37, 895 — Seitenbereich unsicher).

**Kap. 4 (`kap04_quantisierung.tex`):** g = η + h, Dimensionsanalyse
[G] = Masse⁻², effektive Kopplung G·E², Nichtrenormierbarkeit
(EFT-Einordnung ehrlich), konzeptionell: Superposition von
Kausalstrukturen + Lochargument, Schlussabschnitt = geforderter
Übergang: nichtperturbativ + hintergrundunabhängig → kanonisch →
Constraint-Form (löst Kap. 5 aus). Referenzen NEU [PRÜFEN]:
tHooftVeltman1974 (Titel/Seiten unsicher), GoroffSagnotti1986
(Titel/Band unsicher).

**Beschluss für Kap. 1:** Ein Satz zur Rolle von Teil I/II —
einführender Kontext aus der Literatur, kein eigener Beitrag; der
eigene Anteil liegt in Teil III.

Build: fehlerfrei, 50 S.

---

## OFFENE AUFGABE — Belegstand Teil I/II (vor Endfassung)

Teil III ist durch den Code gedeckt; Teil I/II NICHT. Alle Aussagen der
Kap. 2–7 müssen gegen vom Autor selbst gelesene Quellen belegt werden.
Frei zugänglich und priorisiert: Isham gr-qc/9210011, Moreva
arXiv:1310.4691, Rovelli 1996 (arXiv-Fassung vorhanden; Nummer prüfen),
GLM 2015 (arXiv-Fassung vorhanden; Nummer prüfen), ADM-Nachdruck
gr-qc/0405109.

**A. Mit diesen freien Quellen abdeckbar:**
- Kap. 5.1 (Hamiltonsche Form, Constraints, Dirac-Verfahren):
  Isham gr-qc/9210011 (Review deckt den Formalismus).
- Kap. 5.2 (Problem der Zeit, drei Varianten): Isham — Kernthema des
  Reviews; Kuchař-Zitat könnte auf "vgl. auch" zurückgestuft werden.
- Kap. 5.3 (Operatorordnung, kein Superraum-Maß): Isham.
- Kap. 6.2 (Moreva-Experiment): arXiv:1310.4691 vollständig.
- Kap. 6.2 (Rovelli relationale QM): Rovelli 1996 arXiv-Fassung.
- Kap. 7.1–7.2 (Kuchař-Einwand + GLM-Antwort): GLM-2015-arXiv referiert
  beides — als Sekundärbeleg für die Darstellung des Einwands tauglich.
- Kap. 7.3 (Uhrenwahl-/Vielwahl-Problem): Isham.
- Kap. 3.1 (Kaluza-Original): freie englische Übersetzung
  arXiv:1803.08616 (ergänzt 2026-07-25).

**B. Weitere Quelle nötig (Paywall oder nicht auf arXiv):**
- Kap. 6.1: Inhalt des PaW-Originals 1983 (bedingte Wahrscheinlichkeiten,
  "Evolution without evolution") — Original nötig, wenn dem Paper
  konkrete Aussagen zugeschrieben werden; sonst über GLM/Moreva als
  Sekundärdarstellung umformulierbar.
- Kap. 6.1: Wootters 1984 (Beispielrechnungen) — IJTP, Paywall.
- Kap. 6.2: Rovelli 1991 (Zeit-Hypothese) — PRD 1991, vermutlich nicht
  auf arXiv; ggf. streichen oder über Rovelli 1996 abdecken.
- Kap. 7.1: wörtliche/spezifische Zuschreibungen an Kuchař 1992 —
  Original (Nachdruck IJMPD 2011, Paywall) nötig, falls mehr als die
  GLM-Sekundärdarstellung behauptet wird.
- Kap. 5.1: Originalzuschreibungen DeWitt 1967 / Wheeler 1968 — für die
  bloße Benennung reicht Isham als Sekundärquelle; für inhaltliche
  Zuschreibung Original nötig.
- Kap. 2.2: ART-Grundaussage (TODO [BELEG] in kap02) — gelesene
  ART-Quelle festlegen.
- Kap. 3: Klein 1926 (Z. Phys. + Nature) — Originale oder gelesene
  Sekundärquelle zur KK-Theorie. (Kaluza 1921 ist über die freie
  Übersetzung arXiv:1803.08616 in Kategorie A gewandert.)
- Kap. 4: 't Hooft/Veltman 1974, Goroff/Sagnotti 1986 — Originale oder
  gelesenes Review zur Nichtrenormierbarkeit.

**Offen außerdem:** Review Kap. 2–7 durch den Autor; Anhang-C-Kollision
bestätigen; LeonMaccone2017-Details; 04/05-Skripte auf Zielrechner;
zuletzt Kap. 1 (mit Rollen-Satz), dann Teil IV, Anhänge A/B/D.


## 2026-07-25 — Referenzen verifiziert + Kapitel 2 (Rohentwurf)

**Bibliografie:** Alle 11 Referenzen vom Autor extern verifiziert —
\pruefen entfernt, Vervollständigungen eingepflegt (Seitenbereiche,
Herausgeber, Nachdrucke ADM/Kuchař, DOIs, arXiv-Nummern).
Neu mit \pruefen + Unsicherheits-Kommentar: LeonMaccone2017 (Seiten-/
Heftangabe), Pauli1933 (Band-/Teilangabe, Fußnoten-Seite), 
SakuraiNapolitano (Auflage/Jahr), MTW1973.

**Kap. 8.1:** León/Maccone-Zitat eingebaut (Auflösung des Pauli-Einwands
im PaW-Kontext ist jetzt belegt, nicht mehr scheinbar eigene Überlegung);
"Kapitel 2" → \ref{kap:zwei-theorien}.

**Kapitel 2 (`kap02_zwei_theorien.tex`, in main.tex eingebunden):**
- 2.1 "Notation und Voraussetzungen" (Beschluss: festlegen statt
  erklären): Dirac-Notation, ħ=1, hermitesch/unitär operativ,
  Kronecker-Konvention Gl. (kronecker-konvention) mit expliziter
  Reshape-Konsequenz (trägt Kap. 8.4, dorthin verlinkt),
  Lehrbuchverweis. Qubit-Absatz: Pauli-Matrizen explizit, Bloch-Vektor,
  Präzession (σz, cos/sin-Formeln), Rabi (σx, cos 2Ωt, Frequenz =
  Eigenwertabstand), Identitätsverschiebung (globale Phase) — alles
  als festgelegte Lehrbuchtatsachen.
- 2.2 ART (Metrik dynamisch, Hintergrundunabhängigkeit, Zeit lokal).
- 2.3 QM (Zeit als Parameter, kein Zeitoperator, Kontrast Ort/Zeit).
- 2.4 Pauli-Argument (Verschiebungsargument → kein Grundzustand →
  instabile Materie; erzwungen, nicht Nachlässigkeit; Einordnung:
  Argument gegen kontinuierliche CCR — Ausweg der zyklischen Uhr
  vorverwiesen auf Abschnitt sec:uhr).
- Kap. 9 nennt Rabi/Präzession jetzt mit Verweis auf 2.1.

**Counter:** \setcounter{chapter}{1} vor kap02 (Kap. 1 fehlt noch);
\setcounter{chapter}{4} vor Teil II bleibt (Kap. 3–4 fehlen).

Build: fehlerfrei, 43 S., keine undefinierten Referenzen/Zitate.

**Offen:** Review Kap. 2; LeonMaccone2017/Pauli1933/Sakurai/MTW
verifizieren; als Nächstes Kap. 3+4 (Beschlüsse: Kap. 3 ~3 S. mit
Schlusssatz "klassische Vereinheitlichung berührt Quantisierung nicht";
Kap. 4 läuft auf Übergang zur Constraint-Form zu), zuletzt Kap. 1.


## 2026-07-25 — Kapitel 5–7 (Rohentwürfe) + Verweis-Gegenprüfung

**Vorab umgesetzt:** Ergänzung 1 (Kap. 10, Messgröße B: Fidelität wegen
Phaseninvarianz, 2 Sätze an der Definition).

**Kapitel 5 (`kap05_wheeler_dewitt.tex`):** Kanonische Quantisierung
(ADM → Constraints → Dirac → Ĥψ=0), Problem der Zeit in drei Varianten
(eingefroren / Observablen / Hilbertraum — Arbeit adressiert nur Var. 1,
Var. 3 explizit ausgeklammert mit Begründung fürs endlichdim. Modell),
ehrlicher Zwischenruf (Operatorordnung, kein Superraum-Maß; WdW als
"Strukturvorschlag").

**Kapitel 6 (`kap06_relationaler_ausweg.tex`):** Zeit als Korrelation
(PaW 1983, Wootters 1984, bedingte Wahrscheinlichkeiten), Kontext
(Rovelli 1991/1996, Moreva 2014 als Illustration, ausdrücklich kein
QG-Beweis), Abschnitt 6.3 = geforderte Spielzeugmodell-Rechtfertigung
(Problem der Zeit ist strukturell → an Constraint-Struktur untersuchbar;
Vorgriff auf Kap.-13-Grenze als Bestätigung, nicht Widerruf).

**Kapitel 7 (`kap07_einwaende.tex`):** Kuchař (Zwei-Zeiten/Propagatoren),
GLM-2015-Antwort (Messung modellieren; Konjunktiv, Arbeit bezieht keine
Position), Uhrenwahl-/Vielwahl-Problem, Standpunkt: Rechnungen liegen im
Ein-Zeit-Sektor, Beitrag = Robustheits-Vermessung.

**Referenzen:** 11 Einträge in main.tex, ALLE mit \pruefen. Unsicherheiten
als Kommentar in der Bibliografie UND im Chat gemeldet (Wheeler 1968,
Wootters 1984 Titel, Rovelli 1991, Kuchař-Proceedings, Isham-Band,
Moreva-Autorenliste). KEINE davon als gesichert behandeln.

**Verweis-Gegenprüfung II ↔ III:** Alle Verweise auf existierende Kapitel
laufen jetzt über \ref (kap:wdw, kap:relational, kap:einwaende,
kap:modell, kap:emergente-dynamik, kap:verstimmung, kap:resonanzen);
Build ohne undefinierte Referenzen/Zitate. Hardcodiert bleiben nur
Verweise auf noch nicht existierende Kapitel: "Kapitel 2" (kap08, Pauli),
"Kapitel 2--4" (kap05), "Kapitel 12" (kap08, kap10 3×), "Kapitel 13"
(kap05, kap06, kap07, kap08) → beim Schreiben dieser Kapitel auf \ref
umstellen (Labels dann: kap:zwei-theorien, kap:negativbefunde,
kap:grenzen).

**Chapter-Counter:** \setcounter{chapter}{4} vor Teil II (Kap. 1–4
fehlen); Provisorium entfernen, sobald Kap. 1–4 existieren.

Build: fehlerfrei, 39 S. gesamt.

**Beschlüsse für kommende Kapitel (vom Autor):**
- "Notation und Voraussetzungen" (1–2 S., Ende Kap. 1 oder als 2.1):
  legt fest statt erklärt — Dirac-Notation, ħ=1, hermitesch/unitär
  operativ, Kronecker-Konvention (trägt Reshape-Formel 8.4!),
  Lehrbuchverweis. Unterabschnitt "Das Qubit": Pauli-Matrizen,
  Bloch-Vektor, Präzession (σz), Rabi (σx). Kap. 9 nennt dann nur noch.
- Kap. 4 muss auf den Übergang hinauslaufen: Störungsansatz versagt →
  kanonische Quantisierung → Constraint-Form (löst Kap. 5 aus).
- Kap. 3 auf ~3 Seiten, Schlusssatz: klassische Vereinheitlichung
  berührt das Quantisierungsproblem nicht.
- Reihenfolge weiter: Kap. 2, dann 3+4, zuletzt Kap. 1.

**Offen:** Review Kap. 5–7 durch den Autor; Referenzverifikation;
04/05-Skripte auf Zielrechner.


## 2026-07-25 — Kapitel 11: Überarbeitung nach Gegenlesen (4 Punkte)

**Diagnose zu (1) — Kern des Befunds (Skript `05_resonanz_checks.py`,
Nachtrag in ERGEBNISSE.md):** Clustering in `find_infidelity_minima`
erfordert bitgenaue Gleichheit der Nachbar-Infidelitäten (keine
Toleranz). δ=1 (m=1) und δ=1/3 (m=3) liegen beide exakt mittig; ob
geclustert wird, entscheidet 1 ulp Rundungsrauschen. Sandbox findet den
m=3-Dip bei 0,336 statt 0,333 — die 2,220e-16 des Zielrechners sind
also nicht einmal umgebungsstabil. Artefakt hat zwei Quellen:
Gitterlage UND Detektionsheuristik.

**Textänderungen:**
1. 11.3: Pro-m-Abweichungen und Gefunden-Listen gestrichen; einheitliche
   Aussage (alle auflösbaren Resonanzen innerhalb h/2 ≈ 2,5e-3, an
   partnerlosen Positionen keine). 11.4 gekürzt, nennt beide
   Artefaktquellen + Umgebungsvergleich als Beleg.
2. 11.3 neu: Falsifikations-Gegenprobe ausdrücklich berichtet
   (3/3, 5/5, 5/5 Dips = Vorhersagen, 0 falsch-positive; Skript
   05_resonanz_checks.py, Kriterium h/2 + 1e-9 mit Begründung für den
   Randfall "mittige Resonanz am Nachbarpunkt detektiert").
3. Gl. (11.1): k ∈ ℕ₀ statt k ∈ ℤ.
4. Kap. 9: allgemeine Spektralnorm-Formel ergänzt (Gl. eq:spektralnorm,
   max(|(d−1)ω + max E_j|, |min E_j|) mit Monotonie-Begründung) und
   beide Läufe darunter subsumiert.

Build: fehlerfrei, 29 S.

**Offen:**
- 04_residuen.py und 05_resonanz_checks.py auf Zielrechner wiederholen
  (04: nur ERGEBNISSE.md-Kosmetik; 05: Falsifikationszählung bestätigen —
  strukturell, sollte identisch ausfallen).
- Nächster Schritt: Abhängigkeitsliste Teil III → Teil I/II (liegt
  Autor zur Freigabe vor, siehe Chat). Erst nach Freigabe schreiben.


## 2026-07-25 — Kap. 9/10 überarbeitet (5 Korrekturen) + Kap. 11 (Rohentwurf)

**Korrekturen umgesetzt:**
1. "Strikt invariant": War in Kap. 8 bereits seit voriger Runde drin
   (Z. 174–178) — vermutlich altes PDF gelesen. Ganzes paper/ geprüft:
   Die 2 verbliebenen "globale Phase"-Stellen (kap08:267, kap09:64)
   betreffen die H_Sys-Identitätsverschiebung und sind dort korrekt.
2. Rundungsboden-Größen jetzt durchgehend größenordnungsmäßig
   (Kap. 9: Residuen ~1e-14/~7e-14, relative ~1e-15/~3e-15, Abweichungen
   ~8e-15/~6e-15 inkl. Bildunterschrift; Kap. 10 Sanity: ~3e-15,
   ~4e-16 = 2ε, ~7e-18). Exponenten und Spektralnormen unverändert.
   Spektralnormen als exakte Strukturaussage formuliert — ACHTUNG:
   des Autors Formel (d−1)ω + max(E_j) gilt nur für Lauf 2; bei Lauf 1
   dominiert der negativste EW (0 − 9ω), Norm = max|ωn + E_j|. So im
   Text; im Chat angemerkt.
3. Methodischer Absatz in 9.2: Rundungsboden-Größen nur größenordnungs-
   reproduzierbar, Beleg 7,396e-14 vs. 7,421e-14 aus ERGEBNISSE.md.
   TODO-Kommentar in 9.2 entfernt (Text hängt nicht mehr an Ziffern);
   ERGEBNISSE.md-Nachtrag um Beschluss ergänzt, Rohdaten bleiben wörtlich.
4. Einordnung Kap. 10: Potenzgesetz nur über 2 Dekaden (Fitbereich)
   belegt, darüber Resonanzeinfluss; "kein Schwellenverhalten im
   untersuchten Bereich". Fit-Boden 1e-13 begründet (10.4).
5. Neuer Absatz Einordnung: (A) und (B) als komplementäre Richtungen
   desselben Versagens (Filmrolle hört auf, physikalisch zu sein /
   physikalischer Zustand hört auf, Filmrolle zu sein).

**Kap. 11 Rohentwurf (`kap11_resonanzen.tex`, ~4 S., eingebunden):**
- 11.1 Vorhersage δ = k/m − 1 hergeleitet + Gültigkeitsgrenze k ≤ d−1
  (Fehlstellen als zweiter, falsifizierbarer Teil).
- 11.2 Scan (linspace(0,2,400), h = 5,013e-3, Schwelle 1e-2,
  Cluster-Mittelpunkt-Lokalisierung — aus Skript-Docstring).
- 11.3 Ergebnis + Abbildung 3: alle Positionen und beide Fehlstellen
  (1,667 / 2,000) bestätigt; einheitliche Genauigkeitsaussage "halbe
  Gitterweite ≈ 2,5e-3" für alle m.
- 11.4 Gitterartefakt m=3 gemäß Vorgabe erklärt (399 durch 3 teilbar:
  2/3·399/2 = 133 exakt auf Gitterpunkt, 1/3·399/2 = 66,5 exakt
  mittig + Mittelpunkt-Lokalisierung ⇒ ~ε ist Artefakt, keine
  Präzision).

Build: fehlerfrei, 29 S. gesamt. Teil III damit komplett im Rohzustand.

**Offen:**
- Überarbeitung Kap. 11 durch den Autor.
- 04_residuen.py auf Zielrechner (nur noch für ERGEBNISSE.md-Nachtrag
  relevant, Papiertext hängt nicht mehr an den Ziffern).
- Danach Teil IV (Kap. 12–14), dann Teil I/II, Anhänge A–C.


## 2026-07-25 — Kapitel 10 (Rohentwurf)

**Was steht (`kap10_verstimmung.tex`, ~4,5 S., in main.tex eingebunden):**
- 10.1 Parametrisierung E_1(δ) = −ωm(1+δ), m=1, d=8, ω=1,0,
  ψ0 = (|0⟩+|1⟩)/√2, Scan logspace(1e-4, 1e0, 60) + δ=0.
- 10.2 Messgrößen (A) Residuum des handgebauten Verlaufszustands,
  (B) max. Infidelität via Beinahe-Kern (2 betragskleinste Eigenvektoren,
  Kleinste-Quadrate-Kombination, Konditionierung auf t_0 — Vorgehen aus
  Docstring 03_verstimmung.py), (C) Std der p(t_k) nur als Nebenrolle
  mit Verweis auf Kap. 12.
- 10.3 Sanity δ=0: 3,206e-15 / 4,441e-16 / 6,939e-18, Assertion < 1e-12.
- 10.4 Ergebnis MIT VORGABE-GEWICHTUNG: p(A) = 0,999 linear als DER
  Befund (eigener Absatz zuerst); p(B) = 2,000 danach ausdrücklich als
  Folge des Fidelitätsmaximums bei δ=0 deklariert ("kein unabhängiges
  Ergebnis"); (C) kein Signal (~1e-17) → Kap. 12.
- Abbildung 2 = 03_verstimmung.png (beide Panels); Bildunterschrift
  verweist für den Einbruch nahe δ=1 auf Kap. 11 (Resonanz) und für die
  d-Deckungsgleichheit rechts auf Kap. 12.
- 10.5 Einordnung: sanfte Degradierung, keine Feinabstimmung
  (Konjunktiv: "legt nahe"); Überleitung Resonanzen.

**Zahlen:** alle wörtlich aus ERGEBNISSE.md (Notebook 03, Teil 1),
Dezimalkomma-Notation.

**Offen:**
- Überarbeitung durch den Autor steht aus.
- Weiterhin offen (aus Kap. 9): 04_residuen.py auf Zielrechner laufen
  lassen, vorläufige Zahlen ersetzen.
- Kap. 11 (Resonanzstruktur, Abbildung 3 = 03_resonanzen.png) als
  Nächstes.


## 2026-07-25 — Kapitel 9: Überarbeitung nach Gegenlesen (5 Korrekturen)

**Eingebaut:**
1. Lauf-1-Residuum jetzt quantitativ: neues Skript `notebooks/04_residuen.py`
   (Residuum, Spektralnorm, relatives Residuum, eps-Vielfache für beide
   Läufe); Werte als Nachtrag in ERGEBNISSE.md. Toleranz von
   is_physical_state (1e-9) im Text genannt.
2. Zweck der zwei Läufe ergänzt (Lauf 1 = Basistest: σx nicht diagonal
   in Rechenbasis); 01_emergente_zeit.png als Abbildung eingebunden,
   Bildunterschrift nennt den Zweck.
3. Residuums-Skala korrigiert: Vergleich jetzt gegen Spektralnorm
   ‖H_ges‖_op (9ω bzw. 22ω, strukturell + numerisch bestätigt);
   relatives Residuum ≈ 5,7·eps bzw. ≈ 15·eps.
4. "Nur globale Phase" → strikte Invarianz e^{-iH_ges t}|Ψ⟩ = |Ψ⟩ in
   Kap. 8 (Abschn. 8.2) und Kap. 9 (Abschn. 9.4). Die zwei verbliebenen
   "globale Phase"-Stellen betreffen die Identitätsverschiebung von
   H_Sys und sind dort korrekt.
5. Dezimalkomma durchgängig (1{,}0; 7{,}396; 8{,}438; 5{,}662; …).
   Kap. 8 enthält keine Dezimalzahlen.

**⚠️ OFFEN — Zahlen vorläufig:** Sandbox reproduziert Lauf-2-Residuum
nicht exakt (7,421e-14 statt 7,396e-14; Python 3.10/NumPy 2.2.6 statt
3.14.2). Lauf-1-Wert (1,138e-14) und beide relativen Residuen stammen
aus der Sandbox. VOR ENDFASSUNG: `python notebooks/04_residuen.py` auf
dem Zielrechner ausführen, ERGEBNISSE.md-Nachtrag und die markierten
Zahlen in kap09 (TODO-Kommentar in Abschn. 9.2) ersetzen.

Build geprüft: fehlerfrei. Kap. 10 als Nächstes (Vorgabe: linearer
Exponent des Residuums ist DER Befund; quadratischer Infidelitäts-
Exponent folgt weitgehend aus Maximum der Fidelität bei δ=0 — in dieser
Reihenfolge und Gewichtung darstellen).


## 2026-07-25 — Kapitel 9 (Rohentwurf)

**Was steht (`kap09_emergente_dynamik.tex`, 4 S., in main.tex eingebunden):**
- 9.1 Aufbau: Lauf 1 (Notebook 01, d=16, H_sys = −8·1 + σx, EW −7/−9,
  ψ0 = |0⟩_z, Rabi) und Lauf 2 (Notebook 02, d=24,
  H_sys = 0.5ωZ − 1.5ωI, EW −1/−2, ψ0 = |+x⟩, Präzession) mit
  analytischer Referenz cos/sin.
- 9.2 Residuum: Lauf 1 "True" (wörtliche Ausgabe), Lauf 2
  ‖H_ges|Ψ⟩‖ = 7.396e-14. Einordnung vorsichtig formuliert
  ("verträglich mit Rundungsrauschen", "legt nahe").
- 9.3 Vergleich + Abbildung (figures/02_vergleich.png = Abbildung 1 der
  Gliederung): max. Abweichungen 8.438e-15 (σx), 5.662e-15 (σy),
  insgesamt 8.438e-15.
- 9.4 Zirkularität offen behandelt (Vorgabe): Fit allein = Konsistenz-
  prüfung/Zirkel, Aussage erst aus Fit UND Residuum zusammen.
  Überleitung zur Verstimmungsfrage (Kap. 10).

**Zahlen:** alle wörtlich aus ERGEBNISSE.md (Notation e-14 → ×10⁻¹⁴,
Ziffern unverändert). "Rund dreizehn Größenordnungen" ist Einordnung
von 7.396e-14 gegen ω = 1.0, keine neue Zahl.

**Klärung:** Abbildungen 01/02 sind Einzelpanels; die Labels (a)/(d) in
ERGEBNISSE.md sind Ausgabezeilen des Skripts, keine Panels — im Text
daher nicht verwendet.

**Offen:**
- Überarbeitung durch den Autor steht aus.
- figures/01_emergente_zeit.png bisher unbenutzt (Gliederung sieht für
  Kap. 9 nur eine Abbildung vor; Lauf 1 nur im Text). Entscheiden, ob
  sie zusätzlich rein soll.
- Kap. 10 (Verstimmung, Abbildung 2) als Nächstes.


## 2026-07-25 — Kapitel 8: Überarbeitung nach externer Gegenrechnung

**Eingebaut (4 Korrekturen):**
1. Geometrische Summe jetzt als exakte Fallunterscheidung (Gl. geom-summe)
   mit x = n + E_j/ω: Vielfaches von d → d; ganzzahlig, kein Vielfaches → 0
   (exakt, da r^d = 1, r ≠ 1); nicht ganzzahlig → geschlossene Form,
   Verweis auf Kap. 10. Unter Kommensurabilität: x = n − n_j ganzzahlig,
   |x| < d, daher greift Fall 1 nur bei n = n_j, sonst Fall 2.
2. Präzisiert: p(t_k) = ‖ψ(t_k)‖² = 1/d (Betragsquadrat, nicht Norm),
   eigene Gleichung, Verweis auf Negativbefund in Kap. 12.
3. Kern-Dimension ergänzt (Abschn. 8.2): zweidimensional im kommensurablen
   Fall; belegt gegen test_kern_ist_nichtleer_bei_kommensurablem_spektrum
   (d = 4) plus d-unabhängiges Abzählargument; zusätzlich per direktem Lauf
   von constraint_kernel für d = 4, 8, 16 verifiziert (nicht im Text zitiert,
   da nicht im Repo). Hinweis auf Beinahe-Kern-Auswahl in Kap. 10
   (Formulierung an Notebook-03-Vorgehen angepasst: Kern bleibt unter
   Verstimmung NICHT zweidimensional; gewählt werden die zwei
   betragskleinsten Eigenvektoren).
4. Pauli-Absatz bleibt, verweist jetzt auf Kap. 2 statt das Argument zu
   wiederholen; Abschnitt 8.5 auf "Numerische Umsetzung" eingedampft
   (Zusammenfassungs-Absatz gestrichen).

Build geprüft: fehlerfrei, keine undefinierten Referenzen.

**Vorgabe für Kap. 9 (vom Autor):** Fit allein zeigt nichts (Verlaufszustand
enthält die Schrödinger-Lösung per Konstruktion); Aussage entsteht erst aus
Fit UND Residuum ‖H_ges|Ψ⟩‖ zusammen. Muss im Kapitel offen stehen.


## 2026-07-25 — Struktur + Kapitel 8 (Rohentwurf)

**Was steht:**
- `main.tex`: Hauptdatei mit Include-Struktur für alle 14 Kapitel und Anhänge
  (nur Kap. 8 aktiv, Rest auskommentiert). Eigene Makros: `\dket`, `\pruefen`,
  Dirac-Notation ohne `physics`-Paket (Portabilität). `\setcounter{chapter}{7}`
  ist ein Provisorium, bis Kap. 1–7 existieren.
- `kap08_modell.tex`: Rohentwurf Kapitel 8 gemäß Gliederung —
  zyklische Uhr (Energie-/Zeitbasis), Begründung der Fourier-Minus-Konvention
  (Gl. „tick" + Vorzeichen der emergenten Schrödinger-Gleichung),
  H_ges ohne Wechselwirkungsterm, Herleitung der Kommensurabilitätsbedingung
  −E_j/ω ∈ {0,…,d−1} über die geometrische Summe, Konditionierung
  (Definition, Reshape-Rechenweg, beide Herleitungswege), Normierung/
  Erwartungswerte, kurze Zusammenfassung mit Verweis auf Anhang A/B.
- Build geprüft (pdflatex, 2 Läufe): fehlerfrei, keine undefinierten Referenzen.

**Zahlen:** Kapitel 8 enthält bewusst keine numerischen Ergebnisse.

**Referenzen:** Nur Page & Wootters 1983 (Phys. Rev. D 27, 2885), markiert
mit \pruefen — noch nicht verifiziert.

**Offen:**
- Überarbeitung durch den Autor steht aus (Rohentwurf-Status).
- Seitenbudget Kap. 8 ist 5 S.; Entwurf ist eher am oberen Rand — beim
  Überarbeiten ggf. kürzen (Kandidaten: Pauli-Absatz, Zusammenfassung).
- Anhang A (Herleitung Konditionierungsformel) und B (Code) werden aus
  Kap. 8 referenziert, existieren noch nicht.
- Altes `paw_zeit.tex` unangetastet; nach Übernahme brauchbarer Teile
  entscheiden, ob es gelöscht wird.
- Kap. 9 (Emergente Dynamik, Abbildung 1) als Nächstes.
