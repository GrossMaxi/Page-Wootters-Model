"""Residuen-Nachtrag für Kapitel 9: absolute und relative Residuen beider Läufe.

Hintergrund
-----------
Kapitel 9 der Arbeit berichtet für Lauf 2 (``02_vergleich.py``) das Residuum
``||H_ges |Psi>||``. Für Lauf 1 (``01_emergente_zeit.ipynb``) existierte bisher
nur die boolesche Ausgabe von ``is_physical_state``. Dieses Skript ermittelt
für beide Läufe

* das absolute Residuum ``||H_ges |Psi>||``,
* die Spektralnorm ``||H_ges||_op`` (größter Eigenwertbetrag),
* das relative Residuum ``||H_ges |Psi>|| / ||H_ges||_op``,
* dessen Verhältnis zum Maschinenepsilon (float64).

Die Parameter sind exakt die der Notebooks 01 und 02 (siehe ERGEBNISSE.md).

Ausführen
---------
    python notebooks/04_residuen.py
"""

from __future__ import annotations

import pathlib
import sys

import numpy as np

# --- src/ importierbar machen, ohne Installation -------------------------
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "src"))

from paw_zeit.clock import CyclicClock
from paw_zeit import operators as ops
from paw_zeit.constraint import history_state, total_hamiltonian

EPS = np.finfo(float).eps  # Maschinenepsilon für float64


def analysiere(name: str, d: int, h_sys: np.ndarray, psi0: np.ndarray) -> None:
    """Berechnet und druckt Residuum, Spektralnorm und relatives Residuum."""
    clock = CyclicClock(d=d, omega=1.0)
    psi = history_state(clock, h_sys, psi0)
    h_ges = total_hamiltonian(clock.hamiltonian(), h_sys)

    residuum = np.linalg.norm(h_ges @ psi)
    # H_ges ist hermitesch, also Spektralnorm = größter Eigenwertbetrag.
    op_norm = np.max(np.abs(np.linalg.eigvalsh(h_ges)))
    relativ = residuum / op_norm

    print(f"{name} (d = {d}):")
    print(f"  Residuum  ||H_ges |Psi>||            = {residuum:.3e}")
    print(f"  Spektralnorm ||H_ges||_op            = {op_norm:.3f}")
    print(f"  relatives Residuum                   = {relativ:.3e}")
    print(f"  relatives Residuum / Maschineneps    = {relativ / EPS:.2f}")


def main() -> None:
    print(f"Maschinenepsilon (float64): {EPS:.3e}\n")

    # Lauf 1 = Notebook 01: H_sys = -(d/2)*I + sigma_x, psi0 = |0>_z.
    analysiere(
        "Lauf 1 (Notebook 01)",
        d=16,
        h_sys=-(16 / 2) * ops.pauli("I") + ops.pauli("X"),
        psi0=np.array([1, 0], dtype=complex),
    )
    print()
    # Lauf 2 = Notebook 02: H_sys = 0.5*omega*Z - 1.5*omega*I, psi0 = |+x>.
    analysiere(
        "Lauf 2 (Notebook 02)",
        d=24,
        h_sys=0.5 * ops.pauli("Z") - 1.5 * ops.pauli("I"),
        psi0=np.array([1, 1], dtype=complex) / np.sqrt(2),
    )


if __name__ == "__main__":
    main()
