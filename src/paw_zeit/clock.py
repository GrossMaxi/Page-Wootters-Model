"""Die zyklische Quantenuhr des Page-Wootters-Modells.

Im Page-Wootters-Mechanismus gibt es keine äußere, klassische Zeit. Zeit wird
stattdessen durch ein zusätzliches Quantensystem – die *Uhr* – repräsentiert.
Dieses Modul realisiert eine endlichdimensionale, *zyklische* Uhr mit ``d``
unterscheidbaren Zeigerstellungen. Zwei Basen spielen dabei die Hauptrolle und
sind über die diskrete Fourier-Transformation miteinander verbunden:

* die **Energiebasis** ``|n⟩`` (Eigenzustände des Uhr-Hamiltonoperators), und
* die **Zeitbasis** ``|t_k⟩`` (die "Zeigerstellungen", auf die später bedingt
  wird).

Diese Struktur ist das diskrete Analogon des kanonischen Paares aus Energie und
Zeit: Der Zeitoperator und der Hamiltonoperator sind zueinander Fourier-
konjugiert, so wie Ort und Impuls. Die Zyklizität (``d`` diskrete Werte, modulo
``d``) umgeht dabei das Pauli-Theorem, das einen echten selbstadjungierten
Zeitoperator bei nach unten beschränktem, kontinuierlichem Spektrum verbietet.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np


@dataclass
class CyclicClock:
    """Eine zyklische Quantenuhr mit ``d`` gleichabständigen Zeigerstellungen.

    Die Uhr besitzt einen ``d``-dimensionalen Hilbertraum. In der Energiebasis
    ``|n⟩`` (n = 0..d-1) ist der Hamiltonoperator diagonal mit äquidistanten
    Eigenwerten ``E_n = omega * n``. Genau diese Gleichabständigkeit sorgt
    dafür, dass die unitäre Zeitentwicklung ``exp(-i H_clock t)`` die
    Zeigerstellungen zyklisch ineinander überführt – die Uhr "tickt" also im
    Kreis und kehrt nach der Periode ``T = 2π/omega`` zu ihrem Ausgangszustand
    zurück.

    Attribute
    ---------
    d:
        Anzahl der Zeigerstellungen bzw. Energieniveaus (Dimension der Uhr).
    omega:
        Energieabstand benachbarter Niveaus. Setzt die Grundeinheit der Zeit:
        die Periode ist ``2π/omega``, der Zeitschritt zwischen benachbarten
        Zeigerstellungen ist ``2π/(omega*d)``.
    """

    d: int
    omega: float = 1.0

    def __post_init__(self) -> None:
        # Eine Uhr braucht mindestens zwei unterscheidbare Zeigerstellungen,
        # sonst gibt es keine Dynamik ("keine zwei Zeitpunkte").
        if self.d < 2:
            raise ValueError("Die Uhr benötigt mindestens d = 2 Zustände.")
        if self.omega <= 0:
            raise ValueError("omega muss positiv sein (Energieskala der Uhr).")

    # ------------------------------------------------------------------
    # Basiszustände
    # ------------------------------------------------------------------
    def energy_state(self, n: int) -> np.ndarray:
        """Liefert den ``n``-ten Energie-Eigenzustand ``|n⟩`` als Spaltenvektor.

        Die Energie-Eigenzustände sind die stationären Zustände der Uhr: unter
        der Zeitentwicklung sammeln sie lediglich eine globale Phase
        ``exp(-i E_n t)`` und ändern ihre physikalische Bedeutung nicht. Sie
        sind die Basis, in der der Uhr-Hamiltonoperator diagonal ist.

        Parameter
        ---------
        n:
            Index des Energieniveaus (0 <= n < d).

        Rückgabe
        --------
        Ein ``d``-dimensionaler Einheitsvektor (Standardbasisvektor).
        """
        if not 0 <= n < self.d:
            raise ValueError(f"Energieindex n={n} außerhalb von [0, {self.d}).")
        vec = np.zeros(self.d, dtype=complex)
        vec[n] = 1.0
        return vec

    def time_state(self, k: int) -> np.ndarray:
        """Liefert die ``k``-te Zeigerstellung ``|t_k⟩`` als Spaltenvektor.

        Die Zeitzustände sind die diskrete Fourier-Transformierte der
        Energiebasis::

            |t_k⟩ = (1/√d) · Σ_n exp(-i 2π k n / d) |n⟩

        Sie sind die "Ziffernblatt-Positionen" der Uhr und bilden – wie die
        Energiebasis – eine vollständige Orthonormalbasis. Physikalisch
        entsprechen sie maximal *unbestimmter* Energie und maximal *bestimmter*
        Zeit: das diskrete Gegenstück zur Energie-Zeit-Unschärfe. Auf genau
        diese Zustände wird im Konditionierungsschritt projiziert, um aus dem
        zeitlosen Gesamtzustand den Systemzustand "zur Uhrzeit k" zu gewinnen.

        Parameter
        ---------
        k:
            Index der Zeigerstellung (0 <= k < d), entspricht dem Zeitpunkt
            ``t_k = k · 2π/(omega·d)``.

        Rückgabe
        --------
        Ein normierter ``d``-dimensionaler komplexer Vektor.
        """
        if not 0 <= k < self.d:
            raise ValueError(f"Zeitindex k={k} außerhalb von [0, {self.d}).")
        n = np.arange(self.d)
        # Fourier-Koeffizienten: gleichverteilter Betrag, linear fallende Phase.
        # Das Minuszeichen ist die Standardkonvention, unter der die spätere
        # Konditionierung exakt die Schrödinger-Entwicklung exp(-i H_sys t) ergibt.
        return np.exp(-2j * np.pi * k * n / self.d) / np.sqrt(self.d)

    def times(self) -> np.ndarray:
        """Gibt die physikalischen Zeitwerte ``t_k`` aller Zeigerstellungen zurück.

        Die ``d`` Zeigerstellungen sind gleichmäßig über eine volle Periode
        ``T = 2π/omega`` verteilt. Diese Funktion liefert das zugehörige Raster
        ``t_k = k · T/d`` – nützlich als x-Achse, wenn man Erwartungswerte über
        die emergente Zeit aufträgt.
        """
        period = 2 * np.pi / self.omega
        return np.arange(self.d) * period / self.d

    # ------------------------------------------------------------------
    # Operatoren
    # ------------------------------------------------------------------
    def hamiltonian(self) -> np.ndarray:
        """Der Uhr-Hamiltonoperator ``H_clock = omega · diag(0, 1, …, d-1)``.

        Dieser Operator erzeugt die Zeitentwicklung der Uhr. Seine äquidistanten
        Eigenwerte bewirken, dass ``exp(-i H_clock Δt)`` mit dem Elementarschritt
        ``Δt = 2π/(omega·d)`` die Zeigerstellung ``|t_k⟩`` exakt auf ``|t_{k+1}⟩``
        (modulo ``d``) abbildet. Er ist das diskrete Analogon zu ``H = ω · a†a``
        eines harmonischen Oszillators bzw. zur Energie als Erzeugende von
        Zeittranslationen.

        Rückgabe
        --------
        Eine diagonale ``d×d``-Matrix (hermitesch).
        """
        return self.omega * np.diag(np.arange(self.d)).astype(complex)

    def fourier_matrix(self) -> np.ndarray:
        """Die unitäre diskrete Fourier-Matrix, die Energie- und Zeitbasis verbindet.

        Ihre Spalten sind gerade die Zeitzustände ``|t_k⟩`` in der Energiebasis.
        Als unitäre Transformation wechselt sie zwischen den beiden konjugierten
        Beschreibungen der Uhr – ganz analog zum Basiswechsel zwischen Orts- und
        Impulsdarstellung über die Fourier-Transformation. Der Zeitoperator ist
        in dieser Basis diagonal, während der Hamiltonoperator es in der
        Energiebasis ist.

        Rückgabe
        --------
        Eine unitäre ``d×d``-Matrix.
        """
        n = np.arange(self.d)
        # Äußeres Produkt der Indizes ergibt die Phasenmatrix exp(-2πi k n / d).
        # Spalte k ist genau der Zeitzustand |t_k⟩ (gleiche Vorzeichenkonvention).
        kn = np.outer(n, n)
        return np.exp(-2j * np.pi * kn / self.d) / np.sqrt(self.d)

    def time_operator(self) -> np.ndarray:
        """Der Zeitoperator ``T`` der Uhr (diagonal in der Zeitbasis).

        Der Zeitoperator ordnet jeder Zeigerstellung ihren Zeitwert ``t_k`` als
        Eigenwert zu: ``T |t_k⟩ = t_k |t_k⟩``. Zusammen mit ``H_clock`` bildet er
        das kanonisch konjugierte Paar (Zeit ↔ Energie). Weil die Uhr zyklisch
        ist, ist ``T`` ein sauber definierter, selbstadjungierter Operator auf
        endlichem Raum – der Ausweg um das Pauli-Theorem. In der Energiebasis
        ausgedrückt ist er nicht diagonal; deshalb wird er hier über die
        Fourier-Matrix aus der diagonalen Zeitdarstellung zurücktransformiert.

        Rückgabe
        --------
        Eine hermitesche ``d×d``-Matrix in der Energiebasis.
        """
        f = self.fourier_matrix()
        t_diag = np.diag(self.times()).astype(complex)
        # Rücktransformation: diagonal in Zeitbasis -> Darstellung in Energiebasis.
        return f @ t_diag @ f.conj().T
