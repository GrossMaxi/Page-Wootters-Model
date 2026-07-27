"""paw-zeit — Ein Page-Wootters-Spielzeugmodell für emergente Zeit.

Das Paket demonstriert, wie im Page-Wootters-Mechanismus die vertraute
Zeitentwicklung eines Quantensystems aus einem vollkommen *statischen*
Gesamtzustand hervorgeht – dem endlichdimensionalen Analogon eines Universums
ohne äußere Zeit (Wheeler-DeWitt-Bild der Quantengravitation).

Module
------
operators
    Pauli-Matrizen, Tensorprodukt, Hermitizitäts-/Unitaritätsprüfungen.
clock
    Zyklische Quantenuhr mit Energie- und Fourier-(Zeit-)Basis.
constraint
    Aufbau von ``H_ges = H_clock ⊗ 1 + 1 ⊗ H_sys`` und Kernbestimmung.
conditioning
    Projektion auf Uhrzeigerstellungen und Erwartungswerte über die Zeit.
"""

from __future__ import annotations

from . import clock, conditioning, constraint, operators

__all__ = ["operators", "clock", "constraint", "conditioning"]
__version__ = "0.1.0"
