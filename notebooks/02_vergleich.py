"""Vergleich: emergente Page-Wootters-Dynamik gegen die analytische Referenz.

Dieses Skript prüft quantitativ, dass die aus einem *zeitlosen* Verlaufszustand
konditionierte Dynamik mit der bekannten analytischen Lösung übereinstimmt.

Aufbau
------
Ein Spin präzediert um die z-Achse: ``H_sys = (omega/2) * sigma_z``. Startet er
im Zustand ``|+x>``, so präzediert der Bloch-Vektor in der x-y-Ebene, und es
gilt analytisch exakt::

    <sigma_x>(t) = cos(omega * t),
    <sigma_y>(t) = sin(omega * t).

Damit der Verlaufszustand *exakt* im Kern der Zwangsbedingung liegt, muss das
Spektrum von ``H_sys`` mit der Uhr kommensurabel sein. Deshalb verschieben wir
``H_sys`` um eine Konstante, sodass beide Eigenwerte auf negative, ganzzahlige
Vielfache von ``omega`` fallen. Eine solche Verschiebung erzeugt nur eine
globale Phase ``exp(-i c t)`` und lässt die Erwartungswerte unberührt.

Ausführen
---------
    python notebooks/02_vergleich.py
"""

from __future__ import annotations

import pathlib
import sys

import numpy as np
import matplotlib.pyplot as plt

# --- src/ importierbar machen, ohne Installation -------------------------
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "src"))

from paw_zeit.clock import CyclicClock
from paw_zeit import operators as ops
from paw_zeit.constraint import history_state, total_hamiltonian
from paw_zeit.conditioning import expectation_over_time


def main() -> None:
    # --- Uhr und System aufsetzen ---------------------------------------
    d = 24
    omega = 1.0
    clock = CyclicClock(d=d, omega=omega)

    # Präzession um z mit Frequenz omega; der Shift -1.5*omega schiebt die
    # Eigenwerte (+omega/2, -omega/2) auf (-omega, -2*omega), also kommensurabel.
    h_sys = 0.5 * omega * ops.pauli("Z") - 1.5 * omega * ops.pauli("I")

    # Startzustand |+x> = (|0> + |1>)/sqrt(2): Bloch-Vektor zeigt entlang +x.
    psi0 = np.array([1, 1], dtype=complex) / np.sqrt(2)

    # Zeitloser Verlaufszustand des Gesamtsystems.
    psi = history_state(clock, h_sys, psi0)

    # --- (a) Residuum der Zwangsbedingung -------------------------------
    h_ges = total_hamiltonian(clock.hamiltonian(), h_sys)
    residuum = np.linalg.norm(h_ges @ psi)
    print(f"(a) Residuum ||H_ges |Psi>|| = {residuum:.3e}")

    # --- (b) konditionierte Erwartungswerte -----------------------------
    t = clock.times()
    sx_paw = expectation_over_time(ops.pauli("X"), psi, clock)
    sy_paw = expectation_over_time(ops.pauli("Y"), psi, clock)

    # --- analytische Referenz -------------------------------------------
    sx_ref = np.cos(omega * t)
    sy_ref = np.sin(omega * t)

    # --- (d) maximale Abweichung ----------------------------------------
    abw_x = np.max(np.abs(sx_paw - sx_ref))
    abw_y = np.max(np.abs(sy_paw - sy_ref))
    print(f"(d) Maximale Abweichung <sigma_x>: {abw_x:.3e}")
    print(f"(d) Maximale Abweichung <sigma_y>: {abw_y:.3e}")
    print(f"(d) Maximale Abweichung insgesamt: {max(abw_x, abw_y):.3e}")

    # --- (c) Plot: Punkte (PaW) vs. Linien (analytisch) -----------------
    # Feines Zeitraster nur für die glatten Referenzkurven.
    t_fein = np.linspace(0, t[-1], 400)
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.plot(t_fein, np.cos(omega * t_fein), "-", color="C0",
            label=r"$\cos(\omega t)$ (analytisch)")
    ax.plot(t_fein, np.sin(omega * t_fein), "-", color="C1",
            label=r"$\sin(\omega t)$ (analytisch)")
    ax.plot(t, sx_paw, "o", color="C0", markersize=6,
            label=r"$\langle \sigma_x \rangle$ (Page-Wootters)")
    ax.plot(t, sy_paw, "s", color="C1", markersize=6,
            label=r"$\langle \sigma_y \rangle$ (Page-Wootters)")

    ax.set_xlabel("emergente Uhrzeit $t_k$")
    ax.set_ylabel("Erwartungswert")
    ax.set_title("Emergente Zeit: Page-Wootters gegen analytische Lösung")
    ax.legend(loc="upper right", fontsize=9)
    ax.grid(alpha=0.3)
    fig.tight_layout()

    ausgabe = pathlib.Path(__file__).resolve().parent / "02_vergleich.png"
    fig.savefig(ausgabe, dpi=120)
    print(f"Grafik gespeichert: {ausgabe}")
    plt.show()


if __name__ == "__main__":
    main()
