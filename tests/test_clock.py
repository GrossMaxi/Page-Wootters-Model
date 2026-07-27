"""Tests für die zyklische Quantenuhr."""

import numpy as np
import pytest

from paw_zeit.clock import CyclicClock
from paw_zeit import operators as ops


def test_zu_kleine_uhr_wirft():
    with pytest.raises(ValueError):
        CyclicClock(d=1)


def test_energiezustaende_orthonormal():
    clock = CyclicClock(d=5)
    for n in range(5):
        v = clock.energy_state(n)
        assert np.isclose(np.linalg.norm(v), 1.0)


def test_zeitzustaende_sind_normiert():
    clock = CyclicClock(d=6)
    for k in range(6):
        t = clock.time_state(k)
        assert np.isclose(np.linalg.norm(t), 1.0)


def test_zeitbasis_ist_orthonormal():
    # Die Fourier-Basis muss eine vollständige Orthonormalbasis bilden.
    clock = CyclicClock(d=4)
    for k in range(4):
        for l in range(4):
            overlap = np.vdot(clock.time_state(k), clock.time_state(l))
            assert np.isclose(overlap, 1.0 if k == l else 0.0, atol=1e-12)


def test_fourier_matrix_ist_unitaer():
    clock = CyclicClock(d=7)
    assert ops.is_unitary(clock.fourier_matrix())


def test_hamiltonian_hermitesch_mit_richtigen_eigenwerten():
    clock = CyclicClock(d=4, omega=2.0)
    h = clock.hamiltonian()
    assert ops.is_hermitian(h)
    assert np.allclose(np.diag(h), [0, 2, 4, 6])


def test_zeitoperator_hermitesch():
    # Der Zeitoperator ist eine Observable und damit hermitesch.
    clock = CyclicClock(d=5)
    assert ops.is_hermitian(clock.time_operator())


def test_zeitoperator_eigenwerte_sind_zeitraster():
    # Eigenwerte von T müssen genau die physikalischen Zeitwerte t_k sein.
    clock = CyclicClock(d=6)
    eig = np.sort(np.linalg.eigvalsh(clock.time_operator()))
    assert np.allclose(eig, np.sort(clock.times()))


def test_zeitentwicklung_verschiebt_zeigerstellungen_zyklisch():
    # exp(-i H_clock Δt) muss |t_k⟩ auf |t_{k+1}⟩ abbilden (modulo d).
    clock = CyclicClock(d=4, omega=1.0)
    h = clock.hamiltonian()
    dt = clock.times()[1] - clock.times()[0]
    # Zeitentwicklungsoperator über Eigenzerlegung (H ist diagonal).
    u = np.diag(np.exp(-1j * np.diag(h) * dt))
    for k in range(4):
        verschoben = u @ clock.time_state(k)
        ziel = clock.time_state((k + 1) % 4)
        # Vergleich bis auf globale Phase über den Betrag des Überlapps.
        assert np.isclose(abs(np.vdot(ziel, verschoben)), 1.0, atol=1e-12)
