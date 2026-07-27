"""Tests für Zwangsbedingung, Kernbestimmung und Verlaufszustand."""

import numpy as np

from paw_zeit.clock import CyclicClock
from paw_zeit import operators as ops
from paw_zeit.constraint import (
    constraint_kernel,
    history_state,
    is_physical_state,
    total_hamiltonian,
)


def _kommensurables_h_sys():
    # Qubit mit Eigenwerten -1 und -3 (= -omega*1 und -omega*3), also
    # kommensurabel mit einer Uhr aus d=4 Niveaus bei omega=1.
    return -2 * ops.pauli("I") + ops.pauli("X")


def test_gesamt_hamiltonian_hermitesch_und_dimension():
    clock = CyclicClock(d=4)
    h_ges = total_hamiltonian(clock.hamiltonian(), _kommensurables_h_sys())
    assert h_ges.shape == (8, 8)  # 4 (Uhr) * 2 (Qubit)
    assert ops.is_hermitian(h_ges)


def test_gesamt_hamiltonian_summenstruktur():
    # H_ges muss H_clock ⊗ 1 + 1 ⊗ H_sys exakt reproduzieren.
    clock = CyclicClock(d=3)
    h_sys = ops.pauli("Z")
    h_ges = total_hamiltonian(clock.hamiltonian(), h_sys)
    erwartet = np.kron(clock.hamiltonian(), np.eye(2)) + np.kron(np.eye(3), h_sys)
    assert np.allclose(h_ges, erwartet)


def test_kern_ist_nichtleer_bei_kommensurablem_spektrum():
    clock = CyclicClock(d=4)
    h_ges = total_hamiltonian(clock.hamiltonian(), _kommensurables_h_sys())
    kernel = constraint_kernel(h_ges)
    # Beide Qubit-Energien (-1, -3) finden einen Uhr-Partner -> Kern 2-dimensional.
    assert kernel.shape[1] == 2


def test_kernvektoren_erfuellen_zwangsbedingung():
    clock = CyclicClock(d=4)
    h_ges = total_hamiltonian(clock.hamiltonian(), _kommensurables_h_sys())
    kernel = constraint_kernel(h_ges)
    for j in range(kernel.shape[1]):
        assert is_physical_state(kernel[:, j], h_ges)


def test_verlaufszustand_liegt_exakt_im_kern():
    # Kernaussage des Modells: der history state ist ein zeitloser Zustand.
    clock = CyclicClock(d=4)
    h_sys = _kommensurables_h_sys()
    h_ges = total_hamiltonian(clock.hamiltonian(), h_sys)
    psi0 = np.array([1, 0], dtype=complex)  # |0>_z
    psi = history_state(clock, h_sys, psi0)
    assert is_physical_state(psi, h_ges, tol=1e-9)


def test_verlaufszustand_ist_normiert():
    clock = CyclicClock(d=4)
    h_sys = _kommensurables_h_sys()
    psi = history_state(clock, h_sys, np.array([1, 1], dtype=complex))
    assert np.isclose(np.linalg.norm(psi), 1.0)
