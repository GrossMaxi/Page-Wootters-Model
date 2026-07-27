"""Zwei Nachträge zur Resonanzstudie (Kapitel 11).

(1) Clustering-Diagnose: Unter welcher Bedingung fasst
    ``find_infidelity_minima`` zwei Nachbarpunkte zu einem Dip zusammen,
    und warum greift das bei m = 3 (delta = 1/3), aber nicht bei m = 1
    (delta = 1), obwohl beide Resonanzen exakt mittig zwischen zwei
    Gitterpunkten liegen? Ausgegeben werden die Infidelitätswerte der
    beiden Nachbarpunkte an jeder mittigen Resonanz samt Differenz.

(2) Falsifikationsprüfung: Enthält der Scan lokale Minima unterhalb der
    Detektionsschwelle an Positionen, die NICHT vorhergesagt sind?
    Ein gefundenes Minimum gilt als "vorhergesagt", wenn es näher als
    eine halbe Gitterweite an einer auflösbaren Resonanz k/m - 1
    (k <= d-1) liegt. Alles andere wäre ein falsch-positiver Dip und
    widerlegte die Vorhersage aus Kapitel 11.

Parameter identisch zur Resonanzstudie: d = 8, m = 1, 2, 3,
delta = linspace(0, 2, 400), Schwelle 1e-2.

Ausführen
---------
    python notebooks/05_resonanz_checks.py
"""

from __future__ import annotations

import importlib.util
import pathlib
import sys

import numpy as np

# --- Funktionen aus 03_verstimmung.py wiederverwenden --------------------
_hier = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(_hier.parent / "src"))
_spec = importlib.util.spec_from_file_location(
    "verstimmung", _hier / "03_verstimmung.py"
)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)

compute_metrics = _mod.compute_metrics
predicted_resonances = _mod.predicted_resonances
find_infidelity_minima = _mod.find_infidelity_minima

D = 8
DELTAS = np.linspace(0, 2, 400)
H = DELTAS[1] - DELTAS[0]
SCHWELLE = 1e-2


def infidelitaeten(m: int) -> np.ndarray:
    return np.array([compute_metrics(D, x, m=m)[1] for x in DELTAS])


def diagnose_clustering() -> None:
    print("=" * 68)
    print("(1) Clustering-Diagnose an mittigen Resonanzen")
    print(f"    Gitterweite h = {H:.6e}; Cluster entsteht nur, wenn zwei")
    print("    Nachbarpunkte BEIDE lokale Minima sind, d. h. wenn ihre")
    print("    Infidelitätswerte bitgenau gleich sind (Bedingung '<=').")
    print("=" * 68)
    # Mittige Resonanzen: Index i + 0.5 (i = delta/h - 0.5 ganzzahlig).
    for m in (1, 2, 3):
        infid = infidelitaeten(m)
        print(f"\nm = {m}:")
        for delta_p, k, ok in predicted_resonances(m, D):
            if not ok:
                continue
            idx = delta_p / H  # Gitterindex der Resonanz (evtl. halbzahlig)
            if abs(idx - round(idx)) < 1e-9:
                lage = f"exakt auf Gitterpunkt {round(idx)}"
                print(f"  delta = {delta_p:.3f}: {lage}")
                continue
            lo = int(np.floor(idx))
            hi = lo + 1
            gleich = infid[lo] == infid[hi]
            print(
                f"  delta = {delta_p:.3f}: mittig zwischen {lo} und {hi}; "
                f"infid[{lo}] = {infid[lo]:.17e}, "
                f"infid[{hi}] = {infid[hi]:.17e}; "
                f"Differenz = {infid[hi] - infid[lo]:+.3e}; "
                f"bitgenau gleich: {gleich}"
            )


def pruefe_falsch_positive() -> None:
    print()
    print("=" * 68)
    print("(2) Falsifikationsprüfung: Dips an nicht vorhergesagten Orten?")
    print(f"    Kriterium: gefundenes Minimum weiter als h/2 = {H/2:.3e}")
    print("    von jeder auflösbaren Vorhersage entfernt.")
    print("=" * 68)
    for m in (1, 2, 3):
        infid = infidelitaeten(m)
        gefunden = find_infidelity_minima(DELTAS, infid, schwelle=SCHWELLE)
        aufloesbar = [dp for dp, _, ok in predicted_resonances(m, D) if ok]
        # Toleranz 1e-9: Ein Dip, der exakt an der Auflösungsgrenze h/2
        # liegt (mittige Resonanz, am Nachbarpunkt detektiert), ist der
        # Randfall der Erkennung, kein neuer Ort.
        falsch = [
            g for g in gefunden
            if all(abs(g - dp) > H / 2 + 1e-9 for dp in aufloesbar)
        ]
        print(
            f"  m = {m}: {len(gefunden)} Dips gefunden, "
            f"{len(aufloesbar)} auflösbare Resonanzen vorhergesagt, "
            f"falsch-positive Dips: {len(falsch)}"
            + (f" -> {[f'{g:.3f}' for g in falsch]}" if falsch else "")
        )


if __name__ == "__main__":
    diagnose_clustering()
    pruefe_falsch_positive()
