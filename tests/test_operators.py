"""Tests für die grundlegenden Operatoren und Prüffunktionen."""

import numpy as np
import pytest

from paw_zeit import operators as ops


def test_pauli_matrices_sind_hermitesch():
    # Alle Pauli-Matrizen sind Observablen -> müssen hermitesch sein.
    for label in ("I", "X", "Y", "Z"):
        assert ops.is_hermitian(ops.pauli(label))


def test_pauli_matrices_sind_unitaer():
    # X, Y, Z sind zugleich unitär (Involutionen); nützliche Doppelprüfung.
    for label in ("X", "Y", "Z"):
        assert ops.is_unitary(ops.pauli(label))


def test_pauli_algebra_xy_gleich_iz():
    # Die definierende Pauli-Algebra: X·Y = i·Z.
    xy = ops.pauli("X") @ ops.pauli("Y")
    assert np.allclose(xy, 1j * ops.pauli("Z"))


def test_pauli_unbekanntes_label_wirft():
    with pytest.raises(ValueError):
        ops.pauli("Q")


def test_pauli_gibt_kopie_zurueck():
    # Mutation des Rückgabewerts darf die Modulkonstante nicht verändern.
    x = ops.pauli("X")
    x[0, 0] = 99.0
    assert ops.pauli("X")[0, 0] == 0.0


def test_tensor_dimension_und_wert():
    # Kronecker-Produkt zweier 2x2-Matrizen ist 4x4.
    prod = ops.tensor(ops.pauli("Z"), ops.pauli("I"))
    assert prod.shape == (4, 4)
    # Z ⊗ I ist diagonal mit (+1,+1,-1,-1).
    assert np.allclose(np.diag(prod), [1, 1, -1, -1])


def test_tensor_drei_faktoren():
    prod = ops.tensor(ops.pauli("I"), ops.pauli("I"), ops.pauli("I"))
    assert prod.shape == (8, 8)
    assert np.allclose(prod, np.eye(8))


def test_is_hermitian_erkennt_nichthermitesch():
    nicht_herm = np.array([[0, 1], [0, 0]], dtype=complex)
    assert not ops.is_hermitian(nicht_herm)


def test_dagger_ist_konjugiert_transponiert():
    a = np.array([[1, 2j], [3, 4]], dtype=complex)
    assert np.allclose(ops.dagger(a), a.conj().T)
