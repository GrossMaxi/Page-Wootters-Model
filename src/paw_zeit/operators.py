"""Grundlegende Operatoren und lineare Algebra für das Page-Wootters-Modell.

Dieses Modul stellt die "Bausteine" der Quantenmechanik bereit, aus denen der
gesamte Formalismus des Page-Wootters-Mechanismus zusammengesetzt wird:
Pauli-Matrizen als Generatoren von SU(2), das Tensorprodukt zur Kombination
von Uhr- und System-Hilbertraum sowie Prüffunktionen für Hermitizität und
Unitarität. Physikalisch beobachtbare Größen werden durch hermitesche
Operatoren dargestellt, deshalb sind die Prüffunktionen mehr als bloße
Debug-Hilfen: sie garantieren, dass eine Matrix überhaupt als Observable oder
als Hamiltonoperator zulässig ist.
"""

from __future__ import annotations

from functools import reduce

import numpy as np

# Die vier Pauli-Matrizen (inklusive Identität) bilden eine vollständige Basis
# des Raums der 2x2-hermiteschen Matrizen. Jeder Ein-Qubit-Hamiltonoperator
# lässt sich als reelle Linearkombination dieser vier Matrizen schreiben.
I2 = np.array([[1, 0], [0, 1]], dtype=complex)
SIGMA_X = np.array([[0, 1], [1, 0]], dtype=complex)
SIGMA_Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
SIGMA_Z = np.array([[1, 0], [0, -1]], dtype=complex)

# Namensregister, damit man Operatoren bequem per Zeichenkette anfordern kann.
PAULI = {"I": I2, "X": SIGMA_X, "Y": SIGMA_Y, "Z": SIGMA_Z}


def pauli(label: str) -> np.ndarray:
    """Gibt eine Pauli-Matrix anhand ihres Buchstabens zurück.

    Die Pauli-Matrizen sind die Generatoren infinitesimaler Drehungen eines
    Spin-1/2-Systems und damit die elementaren Observablen eines Qubits.
    ``X`` und ``Y`` mischen die beiden Basiszustände (Spin-Flip), ``Z`` misst
    die Ausrichtung entlang der Quantisierungsachse, ``I`` lässt den Zustand
    unberührt. Als Hamiltonoperator erzeugt eine Pauli-Matrix über
    ``exp(-i H t)`` eine Präzession des Spins.

    Parameter
    ---------
    label:
        Einer der Buchstaben ``"I"``, ``"X"``, ``"Y"`` oder ``"Z"``.

    Rückgabe
    --------
    Die zugehörige 2x2-Matrix als komplexes NumPy-Array (eine Kopie, damit die
    Konstanten des Moduls nicht versehentlich verändert werden).
    """
    key = label.upper()
    if key not in PAULI:
        raise ValueError(f"Unbekannte Pauli-Matrix: {label!r}. Erlaubt: I, X, Y, Z.")
    # Kopie zurückgeben, damit der Aufrufer die Modulkonstanten nicht mutiert.
    return PAULI[key].copy()


def tensor(*operators: np.ndarray) -> np.ndarray:
    """Bildet das Tensor-(Kronecker-)Produkt beliebig vieler Operatoren.

    Der Hilbertraum eines zusammengesetzten Quantensystems ist das
    Tensorprodukt der Einzelräume. Für Operatoren, die jeweils auf einem
    Teilsystem wirken, entspricht die gemeinsame Wirkung dem Kronecker-Produkt.
    Im Page-Wootters-Modell leben Uhr und System auf getrennten Faktoren, und
    genau dieses Produkt verknüpft sie zum Gesamt-Hilbertraum
    ``H_Uhr ⊗ H_System``. Die Reihenfolge der Argumente legt die Reihenfolge
    der Faktoren fest.

    Parameter
    ---------
    *operators:
        Ein oder mehrere quadratische Matrizen. Bei einem einzelnen Argument
        wird dieses (als Kopie) unverändert zurückgegeben.

    Rückgabe
    --------
    Das Kronecker-Produkt aller Operatoren; seine Dimension ist das Produkt der
    Einzeldimensionen.
    """
    if not operators:
        raise ValueError("tensor() benötigt mindestens einen Operator.")
    # reduce faltet np.kron von links nach rechts über die Operatorliste.
    return reduce(np.kron, operators)


def is_hermitian(matrix: np.ndarray, tol: float = 1e-10) -> bool:
    """Prüft, ob eine Matrix (numerisch) hermitesch ist: ``A = A†``.

    Observablen und Hamiltonoperatoren müssen hermitesch sein, denn nur dann
    sind ihre Eigenwerte reell (= mögliche Messwerte bzw. Energien) und ihre
    Eigenvektoren bilden eine vollständige Orthonormalbasis. Die Prüfung
    erfolgt mit einer Toleranz, weil numerische Operationen kleine
    Rundungsfehler einführen, die eine exakt hermitesche Matrix scheinbar
    verletzen würden.

    Parameter
    ---------
    matrix:
        Zu prüfende quadratische Matrix.
    tol:
        Maximal erlaubte betragsmäßige Abweichung zwischen ``A`` und ``A†``.

    Rückgabe
    --------
    ``True``, falls die Matrix innerhalb der Toleranz hermitesch ist.
    """
    matrix = np.asarray(matrix)
    if matrix.ndim != 2 or matrix.shape[0] != matrix.shape[1]:
        raise ValueError("is_hermitian erwartet eine quadratische Matrix.")
    # Größte Abweichung vom konjugiert-transponierten Gegenstück.
    return bool(np.allclose(matrix, matrix.conj().T, atol=tol))


def is_unitary(matrix: np.ndarray, tol: float = 1e-10) -> bool:
    """Prüft, ob eine Matrix (numerisch) unitär ist: ``U†U = 1``.

    Die Zeitentwicklung eines abgeschlossenen Quantensystems ist unitär, weil
    sie die Gesamtwahrscheinlichkeit (Norm des Zustands) erhält. Der
    Zeitentwicklungsoperator ``exp(-i H t)`` eines hermiteschen ``H`` ist stets
    unitär; diese Funktion erlaubt es, das numerisch zu kontrollieren.

    Parameter
    ---------
    matrix:
        Zu prüfende quadratische Matrix.
    tol:
        Toleranz für den Vergleich mit der Identität.

    Rückgabe
    --------
    ``True``, falls ``U†U`` innerhalb der Toleranz die Einheitsmatrix ist.
    """
    matrix = np.asarray(matrix)
    if matrix.ndim != 2 or matrix.shape[0] != matrix.shape[1]:
        raise ValueError("is_unitary erwartet eine quadratische Matrix.")
    identity = np.eye(matrix.shape[0], dtype=complex)
    return bool(np.allclose(matrix.conj().T @ matrix, identity, atol=tol))


def dagger(matrix: np.ndarray) -> np.ndarray:
    """Gibt den adjungierten Operator ``A†`` (konjugiert-transponiert) zurück.

    Der adjungierte Operator tritt überall dort auf, wo Bra-Vektoren ins Spiel
    kommen: Ein Ket ``|ψ⟩`` wird über ``†`` zum Bra ``⟨ψ|``, und Erwartungs-
    werte ``⟨ψ|A|ψ⟩`` sind reell genau dann, wenn ``A = A†``. Diese Kurzform
    macht spätere Ausdrücke lesbarer als ``matrix.conj().T``.
    """
    return np.asarray(matrix).conj().T
