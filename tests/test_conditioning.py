"""Tests für die Konditionierung und die emergente Zeitentwicklung.

Der zentrale Nachweis: Bedingt man den *statischen* Verlaufszustand auf eine
Uhrzeigerstellung, erhält man exakt die Schrödinger-Entwicklung des Systems.
So wird gezeigt, dass Dynamik aus einem zeitlosen Zustand emergiert.
"""

import numpy as np

from paw_zeit.clock import CyclicClock
from paw_zeit import operators as ops
from paw_zeit.constraint import history_state
from paw_zeit.conditioning import (
    condition_on_clock,
    conditional_states,
    expectation,
    expectation_over_time,
)


def _setup():
    clock = CyclicClock(d=4, omega=1.0)
    h_sys = -2 * ops.pauli("I") + ops.pauli("X")  # Eigenwerte -1, -3
    psi0 = np.array([1, 0], dtype=complex)  # |0>_z
    psi = history_state(clock, h_sys, psi0)
    return clock, h_sys, psi0, psi


def _evolve(h_sys, t, psi0):
    # Referenz-Zeitentwicklung exp(-i H t) über die Eigenzerlegung.
    w, v = np.linalg.eigh(h_sys)
    return (v * np.exp(-1j * w * t)) @ v.conj().T @ psi0


def test_konditionierung_reproduziert_schroedinger():
    clock, h_sys, psi0, psi = _setup()
    for k, t_k in enumerate(clock.times()):
        cond = condition_on_clock(psi, clock, k)
        # Auf Norm 1 bringen und mit exp(-iHt)|psi0> bis auf Phase vergleichen.
        cond = cond / np.linalg.norm(cond)
        ref = _evolve(h_sys, t_k, psi0)
        assert np.isclose(abs(np.vdot(ref, cond)), 1.0, atol=1e-10)


def test_conditional_states_form():
    clock, _, _, psi = _setup()
    states = conditional_states(psi, clock)
    assert states.shape == (2, 4)  # d_sys x d_clock


def test_erwartungswert_ist_reell_und_im_intervall():
    # <sigma_z> muss stets in [-1, 1] liegen.
    clock, h_sys, psi0, psi = _setup()
    werte = expectation_over_time(ops.pauli("Z"), psi, clock)
    assert np.all(werte <= 1.0 + 1e-9)
    assert np.all(werte >= -1.0 - 1e-9)


def test_emergente_dynamik_stimmt_mit_direkter_evolution_ueberein():
    # Der aus dem zeitlosen Zustand rekonstruierte <sigma_z>(t)-Verlauf muss
    # dem direkt integrierten Schrödinger-Verlauf gleichen.
    clock, h_sys, psi0, psi = _setup()
    emergent = expectation_over_time(ops.pauli("Z"), psi, clock)
    direkt = []
    for t_k in clock.times():
        p = _evolve(h_sys, t_k, psi0)
        direkt.append((p.conj() @ ops.pauli("Z") @ p).real)
    assert np.allclose(emergent, direkt, atol=1e-9)


def test_dynamik_ist_nicht_konstant():
    # Sanity-Check: das System oszilliert wirklich (sonst keine "Zeit").
    clock, h_sys, psi0, psi = _setup()
    werte = expectation_over_time(ops.pauli("Z"), psi, clock)
    assert np.ptp(werte) > 0.1
