"""Konditionierung: Wie aus einem zeitlosen Zustand Dynamik entsteht.

Der Gesamtzustand ``|Ψ⟩⟩`` des Page-Wootters-Modells ist statisch – er erfüllt
``H_ges |Ψ⟩⟩ = 0`` und "bewegt" sich nicht. Wo kommt dann die vertraute
Zeitentwicklung her? Die Antwort ist der Konditionierungsschritt: Man *fragt die
Uhr*. Projiziert man den Gesamtzustand auf eine bestimmte Zeigerstellung
``|t_k⟩`` der Uhr, so bleibt ein Zustand des Systems übrig – der bedingte
Zustand ``|ψ(t_k)⟩ = ⟨t_k| Ψ⟩⟩``. Lässt man ``k`` über alle Zeigerstellungen
laufen, durchläuft ``|ψ(t_k)⟩`` gerade die Lösungen der Schrödinger-Gleichung

    i d/dt |ψ(t)⟩ = H_sys |ψ(t)⟩.

Zeit ist also nichts, was von außen abläuft, sondern eine *Korrelation*: "Wenn
die Uhr auf k steht, ist das System in |ψ(t_k)⟩." Dieses Modul liefert die
Werkzeuge, um diese bedingten Zustände zu extrahieren und daraus physikalische
Erwartungswerte als Funktion der emergenten Zeit zu berechnen.
"""

from __future__ import annotations

import numpy as np

from .clock import CyclicClock
from .operators import is_hermitian


def condition_on_clock(state: np.ndarray, clock: CyclicClock, k: int) -> np.ndarray:
    """Projiziert den Gesamtzustand auf die Uhrzeit ``k`` und gibt ``|ψ(t_k)⟩`` zurück.

    Der Gesamtzustand lebt in ``H_Uhr ⊗ H_System`` und lässt sich als Matrix mit
    Zeilen = Uhrindex, Spalten = Systemindex auffassen. Die Konditionierung auf
    die Zeigerstellung ``|t_k⟩`` entspricht dem partiellen Skalarprodukt
    ``⟨t_k| ⊗ 1 · |Ψ⟩⟩``: Man kontrahiert den Uhranteil mit dem k-ten
    Zeitzustand und behält den Systemanteil. Das Ergebnis ist der (i.␣A. nicht
    normierte) Systemzustand, den ein Beobachter sieht, *wenn* die Uhr k anzeigt.

    Parameter
    ---------
    state:
        Gesamtzustand der Dimension ``d_clock · d_sys``.
    clock:
        Die zugrundeliegende zyklische Uhr (liefert Dimension und Zeitzustände).
    k:
        Index der Zeigerstellung, auf die bedingt wird.

    Rückgabe
    --------
    Der bedingte Systemzustand als Vektor der Dimension ``d_sys``. Seine Norm
    kodiert die (in diesem Modell konstante) Aufenthaltswahrscheinlichkeit der
    Uhr in Stellung k; für Erwartungswerte wird typischerweise nachnormiert.
    """
    state = np.asarray(state, dtype=complex)
    d_clock = clock.d
    if state.shape[0] % d_clock != 0:
        raise ValueError("Zustandsdimension ist kein Vielfaches der Uhrdimension.")
    d_sys = state.shape[0] // d_clock

    # Umformen in eine (Uhr × System)-Matrix und den Uhranteil mit ⟨t_k| kontrahieren.
    psi_matrix = state.reshape(d_clock, d_sys)
    bra_time = clock.time_state(k).conj()
    return bra_time @ psi_matrix


def conditional_states(state: np.ndarray, clock: CyclicClock, normalize: bool = True) -> np.ndarray:
    """Extrahiert die bedingten Systemzustände für *alle* Zeigerstellungen.

    Diese Funktion führt die Konditionierung für jedes ``k = 0..d-1`` durch und
    stapelt die Ergebnisse. Nebeneinandergelegt bilden die Spalten die
    "Filmrolle" der emergenten Zeitentwicklung: Spalte k ist der Systemzustand
    zur Uhrzeit ``t_k``. Optional wird jeder bedingte Zustand auf Norm 1
    gebracht, damit er direkt als physikalischer Zustand interpretierbar ist
    (die relative Wahrscheinlichkeit der Uhrstellungen ist im Modell ohnehin
    gleichverteilt).

    Parameter
    ---------
    state:
        Gesamtzustand im Produktraum.
    clock:
        Die zyklische Uhr.
    normalize:
        Falls ``True``, wird jeder Spaltenvektor normiert (Nullvektoren bleiben
        unverändert, um Division durch null zu vermeiden).

    Rückgabe
    --------
    Matrix der Form ``d_sys × d_clock``; Spalte k ist ``|ψ(t_k)⟩``.
    """
    columns = []
    for k in range(clock.d):
        psi = condition_on_clock(state, clock, k)
        if normalize:
            norm = np.linalg.norm(psi)
            if norm > 1e-15:
                psi = psi / norm
        columns.append(psi)
    # Spaltenweise stapeln: Ergebnis[:, k] == |ψ(t_k)⟩.
    return np.stack(columns, axis=1)


def expectation(observable: np.ndarray, psi: np.ndarray) -> float:
    """Berechnet den Erwartungswert ``⟨ψ|A|ψ⟩`` einer Observablen im Zustand ``ψ``.

    Der Erwartungswert ist der im Mittel zu erwartende Messwert der Observablen
    ``A`` im Zustand ``ψ`` – die Brücke zwischen dem abstrakten Zustandsvektor
    und einer konkreten, messbaren Zahl. Für eine hermitesche Observable ist das
    Ergebnis reell; der Imaginärteil wird daher (als reiner Rundungsrest)
    verworfen. Der Zustand wird vor der Auswertung normiert, damit der Wert
    unabhängig von einer eventuell fehlenden Normierung des bedingten Zustands
    ist.

    Parameter
    ---------
    observable:
        Hermitesche Observable ``A`` (``d_sys × d_sys``).
    psi:
        Systemzustandsvektor.

    Rückgabe
    --------
    Der reelle Erwartungswert ``⟨ψ|A|ψ⟩ / ⟨ψ|ψ⟩``.
    """
    observable = np.asarray(observable, dtype=complex)
    if not is_hermitian(observable):
        raise ValueError("Erwartungswerte sind nur für hermitesche Observablen reell.")
    psi = np.asarray(psi, dtype=complex)
    norm_sq = np.vdot(psi, psi).real
    if norm_sq < 1e-15:
        raise ValueError("Erwartungswert eines Nullzustands ist nicht definiert.")
    value = np.vdot(psi, observable @ psi) / norm_sq
    # Imaginärteil ist bei hermitescher Observable numerisches Rauschen.
    return float(value.real)


def expectation_over_time(
    observable: np.ndarray, state: np.ndarray, clock: CyclicClock
) -> np.ndarray:
    """Berechnet den Erwartungswert einer Observablen für jede emergente Uhrzeit.

    Dies ist das zentrale physikalische Ergebnis des Modells: Trägt man den
    zurückgegebenen Verlauf gegen ``clock.times()`` auf, sieht man ``⟨A⟩(t)`` –
    also z.␣B. die Rabi-Oszillation eines Spins –, obwohl der Gesamtzustand
    vollkommen statisch ist. Die Dynamik ist ausschließlich in den Korrelationen
    zwischen Uhr und System kodiert und wird durch die Konditionierung sichtbar.

    Parameter
    ---------
    observable:
        Hermitesche System-Observable.
    state:
        Zeitloser Gesamtzustand (Kernvektor der Zwangsbedingung).
    clock:
        Die zyklische Uhr, die die Zeitachse definiert.

    Rückgabe
    --------
    Reelles Array der Länge ``d_clock``; Eintrag k ist ``⟨A⟩`` zur Uhrzeit
    ``t_k``.
    """
    psis = conditional_states(state, clock, normalize=True)
    # Erwartungswert für jede Spalte (= jede Zeigerstellung) auswerten.
    return np.array([expectation(observable, psis[:, k]) for k in range(clock.d)])
