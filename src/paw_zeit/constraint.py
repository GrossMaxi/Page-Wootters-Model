"""Die Wheeler-DeWitt-Zwangsbedingung des Page-Wootters-Modells.

Der Kern des Page-Wootters-Mechanismus ist eine überraschende Behauptung: Das
Universum als Ganzes ist *statisch*. Sein Gesamtzustand ``|Ψ⟩⟩`` lebt im
Produktraum ``H_Uhr ⊗ H_System`` und erfüllt die zeitlose Zwangsbedingung

    H_ges |Ψ⟩⟩ = 0,          mit   H_ges = H_clock ⊗ 1 + 1 ⊗ H_sys.

Das ist das endlichdimensionale Spielzeug-Analogon der Wheeler-DeWitt-Gleichung
der Quantengravitation, in der der Gesamt-Hamiltonoperator ebenfalls
verschwindet und es keine äußere Zeit gibt. Zeit ist in diesem Bild nicht
fundamental, sondern *emergent*: Sie entsteht erst durch die Korrelation
zwischen Uhr und System innerhalb des einen, unveränderlichen Gesamtzustands.
Dieses Modul baut ``H_ges`` auf und bestimmt seinen Kern (Nullraum) – den Raum
der physikalisch erlaubten, "zeitlosen" Zustände.
"""

from __future__ import annotations

import numpy as np

from .clock import CyclicClock
from .operators import is_hermitian, tensor


def total_hamiltonian(h_clock: np.ndarray, h_sys: np.ndarray) -> np.ndarray:
    """Baut den Gesamt-Hamiltonoperator ``H_ges = H_clock ⊗ 1 + 1 ⊗ H_sys``.

    Diese Summenstruktur drückt aus, dass Uhr und System *nicht* wechselwirken:
    Die Energie des Gesamtsystems ist einfach die Summe beider Teilenergien.
    Genau diese Additivität ist es, die später eine saubere Schrödinger-Gleichung
    für das System *relativ zur Uhr* hervorbringt – der Uhr-Term wirkt wie die
    Erzeugende von Zeittranslationen, und die Zwangsbedingung ``H_ges = 0``
    koppelt die Uhrzeit an die Systemdynamik.

    Parameter
    ---------
    h_clock:
        Hamiltonoperator der Uhr (``d_clock × d_clock``, hermitesch).
    h_sys:
        Hamiltonoperator des Systems (``d_sys × d_sys``, hermitesch).

    Rückgabe
    --------
    Der hermitesche Gesamt-Hamiltonoperator der Dimension
    ``d_clock·d_sys × d_clock·d_sys``.
    """
    h_clock = np.asarray(h_clock, dtype=complex)
    h_sys = np.asarray(h_sys, dtype=complex)
    if not is_hermitian(h_clock):
        raise ValueError("H_clock ist nicht hermitesch – kein gültiger Hamiltonoperator.")
    if not is_hermitian(h_sys):
        raise ValueError("H_sys ist nicht hermitesch – kein gültiger Hamiltonoperator.")

    id_clock = np.eye(h_clock.shape[0], dtype=complex)
    id_sys = np.eye(h_sys.shape[0], dtype=complex)
    # Erster Term: Uhr entwickelt sich, System ruht. Zweiter Term: umgekehrt.
    return tensor(h_clock, id_sys) + tensor(id_clock, h_sys)


def constraint_kernel(h_total: np.ndarray, tol: float = 1e-9) -> np.ndarray:
    """Bestimmt den Kern (Nullraum) von ``H_ges`` – die physikalischen Zustände.

    Physikalisch zulässig sind nur die Zustände, die die Zwangsbedingung
    ``H_ges |Ψ⟩⟩ = 0`` erfüllen, also im Eigenraum zum Eigenwert 0 liegen. Diese
    Funktion diagonalisiert den (hermiteschen) Gesamt-Hamiltonoperator und
    sammelt alle Eigenvektoren, deren Eigenwert betragsmäßig unter der Toleranz
    liegt. Die Dimension dieses Kerns sagt, wie viele unabhängige "Universen"
    das Modell zulässt; jeder Kernvektor ist ein zeitloser Gesamtzustand, aus
    dem sich durch Konditionierung eine emergente Zeitentwicklung ablesen lässt.

    Parameter
    ---------
    h_total:
        Der Gesamt-Hamiltonoperator, typischerweise aus ``total_hamiltonian``.
    tol:
        Schwelle, unterhalb derer ein Eigenwert als "null" gilt (fängt
        numerische Rundungsfehler ab).

    Rückgabe
    --------
    Eine Matrix, deren *Spalten* eine Orthonormalbasis des Kerns bilden
    (Form ``dim × k`` bei ``k`` Kernvektoren). Bei leerem Kern hat sie die
    Form ``dim × 0``.
    """
    h_total = np.asarray(h_total, dtype=complex)
    if not is_hermitian(h_total):
        raise ValueError("H_ges muss hermitesch sein, um den Kern reell zu bestimmen.")

    # eigh nutzt aus, dass H hermitesch ist: reelle Eigenwerte, orthonormale
    # Eigenvektoren. Das ist numerisch stabiler als eine allgemeine Zerlegung.
    eigenvalues, eigenvectors = np.linalg.eigh(h_total)
    # Maske aller (näherungsweise) verschwindenden Eigenwerte.
    kernel_mask = np.abs(eigenvalues) < tol
    return eigenvectors[:, kernel_mask]


def is_physical_state(state: np.ndarray, h_total: np.ndarray, tol: float = 1e-9) -> bool:
    """Prüft, ob ein Zustand die Zwangsbedingung ``H_ges |Ψ⟩⟩ ≈ 0`` erfüllt.

    Ein Zustand ist genau dann "physikalisch" im Sinne des Modells, wenn ihn der
    Gesamt-Hamiltonoperator vernichtet – er also im Kern liegt und damit
    zeitlos, aber innerlich korreliert ist. Diese Funktion misst dazu die Norm
    von ``H_ges |Ψ⟩⟩``: verschwindet sie (bis auf die Toleranz), ist die
    Zwangsbedingung erfüllt.

    Parameter
    ---------
    state:
        Zu prüfender Gesamtzustandsvektor.
    h_total:
        Der Gesamt-Hamiltonoperator.
    tol:
        Erlaubte Restnorm.

    Rückgabe
    --------
    ``True``, falls ``|| H_ges |Ψ⟩⟩ || < tol``.
    """
    state = np.asarray(state, dtype=complex)
    residual = np.linalg.norm(np.asarray(h_total, dtype=complex) @ state)
    return bool(residual < tol)


def _unitary_evolution(h_sys: np.ndarray, t: float) -> np.ndarray:
    """Zeitentwicklungsoperator ``exp(-i H_sys t)`` über die Eigenzerlegung.

    Für einen hermiteschen Operator lässt sich die Matrixexponentialfunktion
    exakt aus seinen reellen Eigenwerten ``E_j`` und Eigenvektoren gewinnen:
    ``exp(-i H t) = V · diag(exp(-i E_j t)) · V†``. Das erspart eine schwere
    Abhängigkeit (etwa ``scipy.linalg.expm``) und ist für hermitesche Matrizen
    numerisch sauber, weil ``eigh`` orthonormale Eigenvektoren liefert.
    """
    eigenvalues, eigenvectors = np.linalg.eigh(np.asarray(h_sys, dtype=complex))
    phases = np.exp(-1j * eigenvalues * t)
    return (eigenvectors * phases) @ eigenvectors.conj().T


def history_state(
    clock: CyclicClock, h_sys: np.ndarray, psi0: np.ndarray
) -> np.ndarray:
    """Baut den zeitlosen Verlaufszustand ("history state") des Modells.

    Der Verlaufszustand ist die konkrete Lösung der Zwangsbedingung, die eine
    ganze Geschichte des Systems in *einem* statischen Vektor verschränkt::

        |Ψ⟩⟩ = (1/√d) · Σ_k |t_k⟩ ⊗ exp(-i H_sys t_k) |ψ0⟩

    Jede Uhrzeigerstellung ``|t_k⟩`` ist mit dem zugehörigen, zeitentwickelten
    Systemzustand verschränkt – die "Filmrolle" der Dynamik ist damit vollständig
    in den Korrelationen abgelegt, ohne dass irgendetwas sich bewegt. Bedingt man
    diesen Zustand anschließend auf ``|t_k⟩``, erhält man exakt
    ``exp(-i H_sys t_k)|ψ0⟩`` zurück – so entsteht Schrödinger-Dynamik aus einem
    zeitlosen Universum.

    Wichtig: ``|Ψ⟩⟩`` löst die Zwangsbedingung ``H_ges|Ψ⟩⟩ = 0`` *exakt* nur,
    wenn das Spektrum von ``H_sys`` mit der Uhr kommensurabel ist, d.␣h. jeder
    Eigenwert ``E_j`` erfüllt ``-E_j/omega ∈ {0, 1, …, d-1}``. Dann fällt jede
    Systemenergie genau auf ein Uhr-Energieniveau, und die Summe verschwindet.
    Andernfalls ist ``|Ψ⟩⟩`` nur eine Näherung (endliche Uhrauflösung).

    Parameter
    ---------
    clock:
        Die zyklische Uhr, die das Zeitraster ``t_k`` und die Zeitzustände stellt.
    h_sys:
        Hermitescher System-Hamiltonoperator.
    psi0:
        Anfangszustand des Systems bei ``t = 0`` (wird intern normiert).

    Rückgabe
    --------
    Der normierte Gesamtzustand der Dimension ``d_clock · d_sys``.
    """
    h_sys = np.asarray(h_sys, dtype=complex)
    if not is_hermitian(h_sys):
        raise ValueError("H_sys muss hermitesch sein.")
    psi0 = np.asarray(psi0, dtype=complex)
    psi0 = psi0 / np.linalg.norm(psi0)

    times = clock.times()
    blocks = []
    for k, t_k in enumerate(times):
        # Systemzustand zur Uhrzeit k, verschränkt mit der Zeigerstellung |t_k⟩.
        psi_t = _unitary_evolution(h_sys, t_k) @ psi0
        blocks.append(tensor(clock.time_state(k), psi_t))
    state = np.sum(blocks, axis=0)
    return state / np.linalg.norm(state)
