# paw-zeit — Emergente Zeit im Page-Wootters-Modell

Ein numerisches **Spielzeugmodell** dafür, wie Zeit als *Korrelation* entstehen kann, obwohl der Gesamtzustand statisch ist — das endlichdimensionale Analogon zum Wheeler-DeWitt-Bild der Quantengravitation.

**Python-Paket mit 29 Tests · numerische Studien · 69-seitige Dokumentation (LaTeX).**

> **Was das ist — und was nicht**
>
> Dies ist eine **Reproduktion** eines bekannten Modells ([Page & Wootters 1983](https://doi.org/10.1103/PhysRevD.27.2885)), keine neue Forschung. Es entstand als **Lernprojekt**, um auszuprobieren, wie weit man mit KI-Werkzeugen bei einem vollständigen wissenschaftlichen Projekt kommt — Code, Tests, Auswertung und Dokumentation an einem Tag. Der fachliche Inhalt ist etabliert; neu ist hier nur die konkrete numerische Umsetzung und die Robustheitsstudie.

---

## Die Idee in drei Sätzen

Der Gesamtzustand eines „Universums" aus **Uhr + System** erfüllt die zeitlose Zwangsbedingung

```
H_ges |Ψ⟩ = 0,   mit   H_ges = H_clock ⊗ 1 + 1 ⊗ H_sys
```

Der Zustand ist also **statisch** — nichts entwickelt sich. Trotzdem erhält man die vertraute Schrödinger-Dynamik zurück, sobald man **auf eine Uhrzeigerstellung konditioniert**: Zeit ist dann keine äußere Größe, sondern eine Korrelation zwischen Uhr und System.

## Was das Repository enthält

| | |
|---|---|
| `src/paw_zeit/` | Python-Paket: Operatoren, zyklische Uhr, Zwangsbedingung, Konditionierung |
| `tests/` | **29 Tests** (pytest) — Hermitizität, Spektren, Normierung, physikalische Zustände |
| `notebooks/` | Numerische Studien: emergente Rabi-Oszillation, Verstimmungs-Scan, Resonanzen |
| `paper/` | LaTeX-Dokumentation, 14 Kapitel + 4 Anhänge, 19 Literaturstellen |
| `ERGEBNISSE.md` | **Jede Zahl mit Nachweis** bis zur erzeugenden Code-Zeile |

## Ergebnisse

![Emergente Dynamik aus einem statischen Zustand](paper/figures/01_emergente_zeit.png)

*Aus dem statischen Verlaufszustand entsteht durch Konditionierung auf die Uhr die erwartete Rabi-Oszillation.*

![Vergleich mit der exakten Schrödinger-Lösung](paper/figures/02_vergleich.png)

*Vergleich der konditionierten Erwartungswerte mit der exakten Zeitentwicklung.*

**Auch die Negativbefunde stehen drin** (Kapitel 12): zwei Größen des Verstimmungs-Scans zeigen *kein* Signal. Beide Gründe werden benannt, einer davon ist strukturell. In einer Reproduktionsarbeit gehört das in den Haupttext, nicht in eine Fußnote.

## Reproduzieren

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"

pytest                                  # 29 Tests
python notebooks/02_vergleich.py        # Vergleich mit exakter Lösung
python notebooks/03_verstimmung.py      # Verstimmungs-Scan
```

Minimalbeispiel:

```python
import numpy as np
from paw_zeit.clock import CyclicClock
from paw_zeit import operators as ops
from paw_zeit.constraint import history_state, total_hamiltonian, is_physical_state

d = 16
clock = CyclicClock(d=d, omega=1.0)
h_sys = -(d / 2) * ops.pauli("I") + ops.pauli("X")
psi = history_state(clock, h_sys, np.array([1, 0], dtype=complex))

print(is_physical_state(psi, total_hamiltonian(clock.hamiltonian(), h_sys)))  # True
```

## Zur Entstehung

Aufgebaut mit KI-Unterstützung (Claude) an einem Tag: Modellierung, Implementierung, Tests, numerische Studien und die schriftliche Ausarbeitung. Ich habe das Projekt geführt, strukturiert und geprüft — die Tests laufen, die Zahlen sind reproduzierbar, die Literaturangaben sind echte Arbeiten.

Für mich war es ein Experiment in zwei Richtungen: **Wie weit trägt KI-gestütztes Arbeiten bei einem vollständigen wissenschaftlichen Projekt — und wo muss man selbst nachprüfen?**

## Literatur (Auswahl)

- D. N. Page, W. K. Wootters, *Evolution without evolution: Dynamics described by stationary observables*, Phys. Rev. D **27**, 2885 (1983)
- B. S. DeWitt, *Quantum Theory of Gravity. I. The Canonical Theory*, Phys. Rev. **160**, 1113 (1967)
- R. Arnowitt, S. Deser, C. W. Misner, *The Dynamics of General Relativity* (1962)
- C. J. Isham, *Canonical Quantum Gravity and the Problem of Time* (1993)
- K. V. Kuchař, *Time and Interpretations of Quantum Gravity* (1992)

Vollständige Liste: `paper/main.tex`

## Lizenz

MIT — siehe [LICENSE](LICENSE).

---

*Maximilian Groß · Juli 2026*
