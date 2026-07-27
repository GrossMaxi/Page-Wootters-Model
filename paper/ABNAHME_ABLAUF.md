# Abnahme — Arbeitsreihenfolge

Dieselben Punkte wie in `ENDABNAHME.md`, aber nach Arbeitsgängen
sortiert statt nach Gruppen: Was lässt sich in einer Sitzung gemeinsam
erledigen? Punktnummern verweisen auf `ENDABNAHME.md`.

Realistisch sind **sieben Sitzungen**; S1–S3 sind unabhängig
voneinander und können in beliebiger Reihenfolge laufen.

| Sitzung | Inhalt | Erledigt Punkte | Dauer (grob) | erledigt am |
|---|---|---|---|---|
| **S1** | Referenzbuild auf dem Zielrechner | 0.1 | 30 min | |
| **S2** | Alle Skripte lokal ausführen, ERGEBNISSE.md nachziehen | 1.1, 1.2, 1.3, 1.4 | 1 h | |
| **S3** | Isham-Lektüre (gr-qc/9210011) | 5.1, 5.2, 5.3, 5.5, 3.9 teilw., 5.4 als Sekundärquelle | 3–4 h | |
| **S4** | arXiv-Lektüre: GLM 2015, Moreva 2014, Rovelli 1996 | 3.4, 3.5, 3.7, 3.8 | 2–3 h | |
| **S5** | Referenzdetails + ART-Quelle | 2.1, 2.2, 4.1, 6.1 | 1 h | |
| **S6** | Paywall-Quellen: beschaffen ODER umformulieren | 3.1, 3.2, 3.3, 3.6, 5.7, 5.8 | offen | |
| **S7** | Review der Rohentwürfe, Schlusskontrolle, Export | 6.2, 6.3, 6.4 | mehrere Sitzungen | |

---

## Was ein Arbeitsgang jeweils gemeinsam erledigt

**S1 — Referenzbuild (Blocker).** Erst danach lohnt jede Arbeit an
Umbruch, Abbildungsplatzierung und Seitenzahlen; Ist-Werte in
`GLIEDERUNG.md` anschließend nachtragen. Inhaltliche Sitzungen (S2–S6)
hängen nicht davon ab und können vorher laufen.

**S2 — ein Durchlauf, vier Punkte.** Die Skripte 04 und 05 sowie
`c_scan_partnerlos` laufen in Minuten; der Aufwand steckt im Nachziehen
der `⚠️ VORLÄUFIG`-Blöcke in `ERGEBNISSE.md` und im Entfernen des
TODO-Kommentars in `kap12_negativbefunde.tex` (~Zeile 102). Ergebnis:
alle Zahlen im Paper stammen aus einer Umgebung.

**S3 — Isham deckt am meisten ab.** Das Review (frei auf arXiv) trägt
die gesamte Kapitel-5-Darstellung (5.1 kanonische Quantisierung/ADM,
5.2 Problem der Zeit in Varianten, 5.3 Wohldefiniertheitsprobleme) und
zusätzlich 5.5 (Uhrenwahl-/Vielwahl-Problem in Kap. 7). Für 3.9 belegt
es die Isham-Hälfte der Doppelzuschreibung; die Kuchař-Hälfte bleibt
offen (→ S6). Für 5.4 kann Isham als Sekundärquelle dienen, falls
DeWitt/Wheeler im Original nicht beschafft werden.

**S4 — die drei frei lesbaren arXiv-Arbeiten.** GLM 2015 deckt 3.7 und
3.8 (beide betreffen dieselbe Arbeit — 3.8 zusätzlich die Aussage „in
derselben Arbeit reformuliert“). Moreva 2014 deckt 3.5. Rovelli 1996
deckt 3.4. Nebeneffekt: GLM referiert den Kuchař-Einwand, was für 3.6
eine Sekundärbasis liefern kann (s. Vorschlag V3 unten).

**S5 — Kleinkram gebündelt.** León/Maccone-Heftnummer (2.1) und
van-de-Ven-Prüfung (2.2) sind Datenbankabfragen; die ART-Quelle für 4.1
verlangt eine Entscheidung, welches Lehrbuch tatsächlich gelesen wurde
(dann `\cite` einsetzen und den TODO-Kommentar in
`kap02_zwei_theorien.tex:124–127` entfernen). 6.1 ist ein Blick auf die
Titelseite.

**S6 — Entscheidung pro Stelle.** Für jede Paywall-Quelle: Original
beschaffen (Bibliothek/Fernleihe) oder Aussage umformulieren. Vorschläge
unten.

**S7 — nicht planbar.** Review der noch nicht gegengelesenen
Rohentwürfe (Kap. 12 nach der Verallgemeinerung, Kap. 14, Kap. 1,
Anhänge B–D), danach Schlusskontrolle mit `pruefe_zitate.py` und
PDF-Erzeugung.

---

## Alternativformulierungen für die Paywall-Stellen (Vorschläge)

Noch **nicht eingebaut** — pro Stelle zu entscheiden: Original
beschaffen oder umformulieren. Die Vorschläge stützen die Aussage
jeweils auf eine frei lesbare Sekundärdarstellung und vermeiden die
Zuschreibung an eine ungelesene Quelle.

### 3.1 — Page & Wootters 1983: **keine Ersatzformulierung**

Auf Wunsch des Autors bewusst ausgenommen: Das ist die Arbeit, die
diese Arbeit reproduziert; sie soll im Original gelesen werden. Punkt
3.1 bleibt offen, bis das geschehen ist.

### 3.2 — Wootters 1984 (`kap06_relationaler_ausweg.tex:48`)

*Jetzt:* „Wootters hat die Konstruktion in einer Folgearbeit
weiterverfolgt \cite{Wootters1984}\beleg.“

*Vorschlag V1 (Satz ganz streichen):* Der Satz trägt für die Arbeit
nichts, was der PaW-Verweis nicht schon leistet. Streichen entfernt die
Belegpflicht vollständig.

*Vorschlag V2 (nur Existenz behaupten):* „Die Konstruktion wurde in der
Folgezeit weiterentwickelt; siehe etwa \cite{Wootters1984}.“ — Ein
„siehe etwa“-Verweis behauptet nichts über den Inhalt und braucht keine
Lektüre.

### 3.3 — Rovelli 1991 (`kap06_relationaler_ausweg.tex:71`)

*Jetzt:* „Rovelli hat die These … unabhängig entwickelt
\cite{Rovelli1991}\beleg und später zu einem allgemeinen relationalen
Programm ausgebaut …“

*Vorschlag V3:* Die inhaltliche Aussage auf Rovelli 1996 stützen (frei,
wird in S4 ohnehin gelesen) und 1991 nur als Datierung führen: „Rovelli
hat unabhängig ein relationales Programm entwickelt, in dem Zustände
grundsätzlich Beziehungen zwischen Systemen sind \cite{Rovelli1996};
der Ansatz geht auf frühere Arbeiten zur Zeit in der Quantengravitation
zurück \cite{Rovelli1991}.“ — Die Inhaltsbehauptung hängt dann an der
gelesenen Quelle, die ältere Arbeit wird nur eingeordnet.

### 3.6 — Kuchař 1992 (`kap07_einwaende.tex:22`)

*Jetzt:* „Die einflussreichste Kritik stammt von Kuchař
\cite{Kuchar1992}\beleg. Ihr Kern betrifft Messungen zu zwei
Zeitpunkten …“ (danach zwei Absätze Inhaltsdarstellung).

*Vorschlag V4 (Darstellung explizit als referierte kennzeichnen):* Den
Einwand weiterhin darstellen, aber die Quelle der Darstellung offenlegen
— GLM 2015 referiert ihn ausführlich und wird in S4 gelesen: „Die
einflussreichste Kritik stammt von Kuchař \cite{Kuchar1992}; sie wird
hier in der Fassung wiedergegeben, in der Giovannetti, Lloyd und Maccone
sie diskutieren \cite{GLM2015}.“ — Der Konjunktiv im weiteren Text
(„Kuchařs Analyse zufolge …“) passt dann bereits.

*Hinweis:* 3.9 (`kap07_einwaende.tex:81`, Zuschreibung
„multiple choice problem“ an Kuchař **und** Isham) löst sich teilweise
über S3: Isham belegt seine Hälfte. Falls die Kuchař-Hälfte offen
bleibt, genügt es, die Doppelzuschreibung auf Isham zu reduzieren.
