"""Verstimmungsstudie: Wie robust ist die emergente Zeit gegen Inkommensurabilität?

Im Page-Wootters-Modell liegt der Verlaufszustand nur dann *exakt* im Kern der
Zwangsbedingung, wenn das Spektrum des Systems mit der Uhr kommensurabel ist.
Dieses Skript stimmt das System kontrolliert *ver* und misst, wie schnell die
Konstruktion zusammenbricht.

Setup
-----
* Uhr mit ``d`` Zuständen (Standard ``d = 8``), Kreisfrequenz ``omega``.
* Qubit ``H_sys(delta) = diag(0, -omega * m * (1 + delta))`` mit ``m = 1``.
  Die Eigenzustände sind ``|0>`` (Energie 0) und ``|1>`` (Energie
  ``-omega*(1+delta)``). Bei ``delta = 0`` fallen beide Energien auf
  Uhr-Niveaus (kommensurabler Fall); ``delta > 0`` verstimmt das untere Niveau.
* Anfangszustand ``psi_0 = (|0> + |1>)/sqrt(2)`` — gleiche Besetzung beider
  Niveaus, damit überhaupt Dynamik entsteht.

Gemessene Größen (pro delta)
----------------------------
(A) Residuum ``|| H_ges |Psi_schroedinger> ||``. Der Zustand
    ``|Psi_schroedinger> = (1/sqrt(d)) * Sum_k |t_k> (x) exp(-i H_sys(delta) t_k) |psi_0>``
    wird von Hand als verschränkte "Filmrolle" gebaut. Bei delta=0 löst er die
    Zwangsbedingung exakt; das Residuum misst die Verletzung bei delta>0.

(B) Maximale Infidelität ``1 - |<psi_exakt(t_k)|psi_kond(t_k)>|^2`` über alle
    Uhrstellungen. Hier wird der *physikalische* Kernzustand konditioniert, nicht
    der handgebaute Zustand. Weil der Kern bei delta=0 zweidimensional ist, gehen
    wir so vor:

      1. H_ges diagonalisieren, die zwei betragskleinsten Eigenvektoren als Basis
         ``V`` des (Beinahe-)Kerns nehmen.
      2. Die auf ``t_0`` konditionierten Bilder der beiden Basisvektoren bilden
         die Spalten einer Matrix ``M`` (Dimension d_sys x 2). Gesucht ist die
         Linearkombination ``|Psi> = V c``, deren auf ``t_0`` konditionierter
         Zustand ``M c`` maximale Fidelität mit ``psi_0`` hat.
      3. Die Fidelität ``|<psi_0| M c>|^2 / <M c|M c>`` wird maximal für die
         Kleinste-Quadrate-Lösung ``c`` von ``M c = psi_0`` (Beweis: Rayleigh-
         Quotient, Maximum bei ``c = (M† M)^{-1} M† psi_0``). Genau diese
         Kombination wählen wir und konditionieren erst *sie* auf jedes ``t_k``.

(C) Standardabweichung der Uhr-Ablesewahrscheinlichkeiten
    ``p(t_k) = || <t_k|Psi> ||^2`` des Kernzustands. Bei delta=0 ist die Uhr
    gleichverteilt (flach, std ~ 0); Verstimmung macht die Verteilung uneben.
    (Der handgebaute Schrödinger-Zustand hätte wegen Unitarität *immer* flache
    p(t_k) und wäre als Indikator untauglich — daher der Kernzustand.)

Ausgabe
-------
* Doppelt-logarithmische Plots aller drei Größen gegen delta.
* Wiederholung von (B) für ``d = 4, 8, 16, 32``.
* Gefittete Steigung (Exponent) für kleine delta.
* Assertion: bei delta=0 sind alle drei Größen < 1e-12.

Ausführen
---------
    python notebooks/03_verstimmung.py
"""

from __future__ import annotations

import pathlib
import sys

import numpy as np
import matplotlib.pyplot as plt

# --- src/ importierbar machen -------------------------------------------
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "src"))

from paw_zeit.clock import CyclicClock
from paw_zeit import operators as ops
from paw_zeit.constraint import total_hamiltonian
from paw_zeit.conditioning import condition_on_clock

OMEGA = 1.0
PSI0 = np.array([1, 1], dtype=complex) / np.sqrt(2)  # (|0> + |1>)/sqrt(2)


def h_sys_of(delta: float, omega: float = OMEGA, m: int = 1) -> np.ndarray:
    """H_sys(delta) mit Eigenwerten {0, -omega*m*(1+delta)}.

    Das untere Niveau wird um den Faktor (1+delta) von seiner kommensurablen
    Lage weggeschoben; delta=0 stellt den exakt auflösbaren Fall wieder her.
    """
    return np.diag([0.0, -omega * m * (1 + delta)]).astype(complex)


def _evolve(h_sys: np.ndarray, t: float, psi0: np.ndarray) -> np.ndarray:
    """Exakte Zeitentwicklung exp(-i H_sys t) psi0 über die Eigenzerlegung."""
    w, v = np.linalg.eigh(h_sys)
    return (v * np.exp(-1j * w * t)) @ v.conj().T @ psi0


def schroedinger_state(clock: CyclicClock, h_sys: np.ndarray, psi0: np.ndarray) -> np.ndarray:
    """Baut |Psi_schroedinger> = (1/sqrt(d)) Sum_k |t_k> (x) exp(-i H_sys t_k)|psi0>.

    Von Hand konstruierter Verlaufszustand: jede Uhrzeigerstellung wird mit dem
    zugehörigen zeitentwickelten Systemzustand verschränkt. Anschließend normiert.
    """
    blocks = []
    for k, t_k in enumerate(clock.times()):
        psi_t = _evolve(h_sys, t_k, psi0)
        # |t_k> (x) psi_t  als Kronecker-Produkt (d_clock*d_sys-Vektor).
        blocks.append(np.kron(clock.time_state(k), psi_t))
    state = np.sum(blocks, axis=0)
    return state / np.linalg.norm(state)


def optimal_kernel_state(
    h_ges: np.ndarray, clock: CyclicClock, psi0: np.ndarray
) -> np.ndarray:
    """Wählt den physikalischen Kernzustand mit bester t_0-Anpassung an psi0.

    Siehe Modul-Docstring, Punkt (B): Die zwei betragskleinsten Eigenvektoren von
    H_ges spannen den (Beinahe-)Kern auf; die Kleinste-Quadrate-Lösung von
    ``M c = psi0`` liefert die Linearkombination mit maximaler Fidelität des auf
    t_0 konditionierten Zustands zu psi0.
    """
    eigenvalues, eigenvectors = np.linalg.eigh(h_ges)
    idx = np.argsort(np.abs(eigenvalues))[:2]  # zwei kleinste |Eigenwert|
    v_sub = eigenvectors[:, idx]  # (dim x 2), Basis des Beinahe-Kerns

    # Spalten von M: auf t_0 konditionierte Bilder der beiden Basisvektoren.
    m = np.stack(
        [condition_on_clock(v_sub[:, j], clock, 0) for j in range(2)], axis=1
    )
    # Kleinste-Quadrate-Lösung von M c = psi0 == argmax der Fidelität mit psi0.
    c, *_ = np.linalg.lstsq(m, psi0, rcond=None)
    psi = v_sub @ c
    return psi / np.linalg.norm(psi)


def compute_metrics(
    d: int, delta: float, omega: float = OMEGA, m: int = 1
) -> tuple[float, float, float]:
    """Berechnet (A) Residuum, (B) max. Infidelität, (C) Std der Uhr-Wahrsch.

    Bündelt die drei Diagnosegrößen für ein festes (d, delta, m) und gibt sie in
    der Reihenfolge (A, B, C) zurück.
    """
    clock = CyclicClock(d=d, omega=omega)
    h_sys = h_sys_of(delta, omega, m)
    h_ges = total_hamiltonian(clock.hamiltonian(), h_sys)

    # (A) Residuum des handgebauten Schrödinger-Zustands.
    psi_s = schroedinger_state(clock, h_sys, PSI0)
    res = float(np.linalg.norm(h_ges @ psi_s))

    # (B) Infidelität des konditionierten Kernzustands.
    psi_kern = optimal_kernel_state(h_ges, clock, PSI0)
    infidelities = []
    probs = []
    for k, t_k in enumerate(clock.times()):
        cond = condition_on_clock(psi_kern, clock, k)
        probs.append(float(np.vdot(cond, cond).real))  # p(t_k) = ||<t_k|Psi>||^2
        norm = np.linalg.norm(cond)
        if norm < 1e-15:
            infidelities.append(1.0)
            continue
        cond_n = cond / norm
        psi_exact = _evolve(h_sys, t_k, PSI0)
        fid = abs(np.vdot(psi_exact, cond_n)) ** 2
        infidelities.append(1.0 - fid)
    max_infid = float(np.max(infidelities))

    # (C) Standardabweichung der Uhr-Ablesewahrscheinlichkeiten.
    std_p = float(np.std(probs))

    return res, max_infid, std_p


def c_scan_partnerlos(
    d: int = 8, m: int = 3, schwelle: float = 1e-12
) -> None:
    """Scan der Größe (C) über delta in [0, 2] — Test der Partner-Bedingung.

    Vorhersage (Kapitel 12): Die Std der p(t_k) des Beinahe-Kernzustands
    ist exakt null, solange der zweitkleinste |Eigenwert| von H_ges aus
    der E_1-Familie stammt (Systemniveau verschieden vom exakten
    Kernvektor |0>|E_0>). Das ist an die Existenz des Uhr-Partners
    m(1+delta) <= d-1 geknüpft; im partnerlosen Bereich rückt der
    zweitkleinste Eigenwert auf omega (E_0-Familie, n=1), beide
    Basisvektoren tragen dasselbe Systemniveau, der Kreuzterm überlebt,
    und p(t_k) ist nicht mehr flach.

    Ausgegeben werden alle delta-Gitterpunkte, an denen (C) die Schwelle
    überschreitet, als zusammenhängende Bereiche.
    """
    deltas = np.linspace(0, 2, 400)
    # Die exakten Kandidatenpunkte zusätzlich einfügen:
    extra = np.array([x for x in ((d - 1) / m - 1, d / m - 1, 2.0)
                      if 0 <= x <= 2])
    deltas = np.unique(np.concatenate([deltas, extra]))

    std_c = np.array([compute_metrics(d, x, m=m)[2] for x in deltas])
    heraus = std_c > schwelle

    print(f"\n(C)-Scan (m = {m}, d = {d}, Schwelle {schwelle:.0e}):")
    print(f"  Partner-Grenze m(1+delta) = d-1  ->  delta = {(d-1)/m - 1:.6f}")
    print(f"  Punkte über Schwelle: {int(heraus.sum())} von {len(deltas)}")
    if heraus.any():
        # Zusammenhängende Bereiche zusammenfassen.
        idx = np.flatnonzero(heraus)
        bloecke = np.split(idx, np.flatnonzero(np.diff(idx) > 1) + 1)
        for b in bloecke:
            lo, hi = deltas[b[0]], deltas[b[-1]]
            print(f"    Bereich: delta in [{lo:.6f}, {hi:.6f}]  "
                  f"(max Std = {std_c[b].max():.3e})")
    else:
        print("    keiner — (C) bleibt überall am Rauschboden.")
    # Kontrollwerte an den Kandidatenpunkten:
    for x in extra:
        j = int(np.argmin(np.abs(deltas - x)))
        print(f"  (C) bei delta = {deltas[j]:.6f}: {std_c[j]:.3e}")


def fit_exponent(delta: np.ndarray, y: np.ndarray, d_max: float = 1e-2) -> float:
    """Fittet die Potenzgesetz-Steigung ``y ~ delta^p`` im doppelt-log Bereich.

    Nur kleine delta (unterhalb ``d_max``) und Werte oberhalb des numerischen
    Rauschbodens (1e-13) gehen ein, damit der Exponent das asymptotische
    Kleinsignal-Verhalten beschreibt.
    """
    mask = (delta > 0) & (delta <= d_max) & (y > 1e-13)
    if mask.sum() < 2:
        return float("nan")
    slope, _ = np.polyfit(np.log10(delta[mask]), np.log10(y[mask]), 1)
    return float(slope)


def predicted_resonances(m: int, d: int) -> list[tuple[float, int, bool]]:
    """Vorhergesagte Resonanzpositionen ``delta = k/m - 1`` im Bereich [0, 2].

    Exakte Auflösbarkeit verlangt, dass die untere Systemenergie
    ``-omega*m*(1+delta)`` auf ein Uhr-Niveau ``-omega*k`` fällt, also
    ``m*(1+delta) = k`` mit ganzzahligem k. Zusätzlich muss ``k <= d-1`` gelten,
    sonst besitzt die endliche Uhr gar kein passendes Energieniveau und es gibt
    keinen echten Dip.

    Rückgabe
    --------
    Liste von ``(delta, k, aufloesbar)``, sortiert nach delta; ``aufloesbar``
    ist ``True`` genau dann, wenn ``k <= d-1``.
    """
    res = []
    for k in range(m, 3 * m + 1):  # delta = k/m - 1 in [0, 2]  ->  k in [m, 3m]
        delta = k / m - 1
        if -1e-12 <= delta <= 2 + 1e-12:
            res.append((delta, k, k <= d - 1))
    return sorted(res)


def find_infidelity_minima(
    deltas: np.ndarray, infid: np.ndarray, schwelle: float = 1e-2
) -> list[float]:
    """Findet die numerischen Infidelitäts-Minima (Resonanzdips) einer Kurve.

    Ein Gitterpunkt gilt als Resonanz, wenn er ein lokales Minimum ist und die
    Infidelität dort unter ``schwelle`` liegt. Zwischen zwei Resonanzen steigt
    die Infidelität auf ein einzelnes Maximum, sodass die Dips die einzigen
    tiefen lokalen Minima sind; die Schwelle trennt sie sauber vom O(1)-Untergrund.
    Ränder (delta=0, delta=2) werden als Kandidaten mit erfasst.

    Liegt eine Resonanz exakt zwischen zwei Gitterpunkten, sind beide Nachbarn
    aus Symmetrie gleich tief und werden beide als Minimum erkannt. Solche
    zusammenhängenden Treffer werden zu *einem* Dip zusammengefasst und über den
    Mittelpunkt sub-Gitter-genau lokalisiert.
    """
    n = len(infid)
    kandidaten = []
    for i in range(n):
        links = infid[i - 1] if i > 0 else np.inf
        rechts = infid[i + 1] if i < n - 1 else np.inf
        if infid[i] <= links and infid[i] <= rechts and infid[i] < schwelle:
            kandidaten.append(i)

    # Benachbarte Indizes (dasselbe Notch) zu Clustern zusammenfassen.
    minima = []
    cluster = []
    for i in kandidaten:
        if cluster and i == cluster[-1] + 1:
            cluster.append(i)
        else:
            if cluster:
                minima.append(float(np.mean(deltas[cluster])))
            cluster = [i]
    if cluster:
        minima.append(float(np.mean(deltas[cluster])))
    return minima


def resonance_study(d: int = 8, m_werte: tuple[int, ...] = (1, 2, 3)) -> None:
    """Lineare Verstimmungsstudie: Resonanzen bei ``delta = k/m - 1``.

    Scannt delta linear über [0, 2] für mehrere Ordnungen m, plottet die
    Infidelität, markiert die vorhergesagten Resonanzpositionen und misst, wie
    weit die numerisch gefundenen Minima davon abweichen.
    """
    deltas = np.linspace(0, 2, 400)
    fig, axes = plt.subplots(len(m_werte), 1, figsize=(10, 9), sharex=True)

    print("Resonanzstudie (delta = k/m - 1):")
    for ax, m in zip(axes, m_werte):
        infid = np.array([compute_metrics(d, x, m=m)[1] for x in deltas])
        preds = predicted_resonances(m, d)
        gefunden = find_infidelity_minima(deltas, infid)

        # Infidelitätskurve (Boden bei 1e-16, damit log-Achse Nullen darstellt).
        ax.semilogy(deltas, np.clip(infid, 1e-16, None), "-", color="C0", lw=1.2)

        # Vertikale Linien: aufgelöste Resonanzen durchgezogen, nicht auflösbare
        # (k > d-1, kein Uhr-Partner) gestrichelt grau.
        for delta_p, k, aufloesbar in preds:
            if aufloesbar:
                ax.axvline(delta_p, color="C3", ls="-", lw=1, alpha=0.7)
            else:
                ax.axvline(delta_p, color="gray", ls="--", lw=1, alpha=0.6)

        ax.set_ylabel("max. Infidelität")
        ax.set_title(f"m = {m}   (Resonanzen bei $\\delta = k/{m} - 1$)")
        ax.grid(alpha=0.3, which="both")

        # --- Abweichung der numerischen Minima von der Vorhersage -----------
        aufloesbare = [dp for dp, _, ok in preds if ok]
        abweichungen = []
        for delta_p in aufloesbare:
            if gefunden:
                nächstes = min(gefunden, key=lambda g: abs(g - delta_p))
                abweichungen.append(abs(nächstes - delta_p))
        max_abw = max(abweichungen) if abweichungen else float("nan")
        pred_str = ", ".join(f"{p:.3f}" for p in aufloesbare)
        print(f"  m={m}: vorhergesagt (auflösbar) = [{pred_str}]")
        print(f"        numerisch gefunden        = "
              f"[{', '.join(f'{g:.3f}' for g in gefunden)}]")
        print(f"        max. Abweichung           = {max_abw:.3e} "
              f"(Gitterweite = {deltas[1] - deltas[0]:.3e})")
        nicht = [f"{dp:.3f}" for dp, _, ok in preds if not ok]
        if nicht:
            print(f"        ohne Uhr-Partner (k>d-1)  = [{', '.join(nicht)}] "
                  f"-> kein Dip erwartet")

    axes[-1].set_xlabel("Verstimmung $\\delta$")
    # Gemeinsame Legende für die Linienbedeutung.
    from matplotlib.lines import Line2D
    legende = [
        Line2D([0], [0], color="C0", lw=1.2, label="max. Infidelität"),
        Line2D([0], [0], color="C3", lw=1, label="Vorhersage $\\delta=k/m-1$ (auflösbar)"),
        Line2D([0], [0], color="gray", ls="--", lw=1, label="Vorhersage ohne Uhr-Partner"),
    ]
    axes[0].legend(handles=legende, fontsize=8, loc="lower right")

    fig.suptitle(f"Resonanzstruktur der emergenten Zeit (d = {d})", y=0.995)
    fig.tight_layout()
    ausgabe = pathlib.Path(__file__).resolve().parent / "03_resonanzen.png"
    fig.savefig(ausgabe, dpi=120)
    print(f"Grafik gespeichert: {ausgabe}\n")


def main() -> None:
    d_standard = 8

    # --- Sanity-Check bei delta = 0 (kommensurabel) ---------------------
    a0, b0, c0 = compute_metrics(d_standard, 0.0)
    print("Sanity-Check bei delta = 0:")
    print(f"  (A) Residuum          = {a0:.3e}")
    print(f"  (B) max. Infidelität  = {b0:.3e}")
    print(f"  (C) Std der p(t_k)    = {c0:.3e}")
    assert a0 < 1e-12, f"Residuum bei delta=0 zu groß: {a0}"
    assert b0 < 1e-12, f"Infidelität bei delta=0 zu groß: {b0}"
    assert c0 < 1e-12, f"Std der p(t_k) bei delta=0 zu groß: {c0}"
    print("  -> Assertion erfüllt: alle drei Größen < 1e-12.\n")

    # --- Verstimmungs-Scan (logarithmisch) ------------------------------
    deltas = np.logspace(-4, 0, 60)
    res_arr = np.empty_like(deltas)
    infid_arr = np.empty_like(deltas)
    std_arr = np.empty_like(deltas)
    for i, delta in enumerate(deltas):
        res_arr[i], infid_arr[i], std_arr[i] = compute_metrics(d_standard, delta)

    # --- Exponenten fitten ----------------------------------------------
    p_res = fit_exponent(deltas, res_arr)
    p_infid = fit_exponent(deltas, infid_arr)
    p_std = fit_exponent(deltas, std_arr)
    print(f"Gefittete Exponenten (y ~ delta^p) für kleine delta (d={d_standard}):")
    print(f"  (A) Residuum:          p = {p_res:.3f}   (erwartet ~1, linear)")
    print(f"  (B) Infidelität:       p = {p_infid:.3f}   (erwartet ~2, quadratisch)")
    if np.isnan(p_std):
        # Kein fitbares Signal: p(t_k) bleibt exakt gleichverteilt. Grund: H_ges
        # ist in der Produktbasis diagonal, die zwei kleinsten Eigenvektoren sind
        # exakte Produktzustände mit orthogonalen Systemanteilen -> p(t_k)=1/d für
        # jedes delta. Physikalisch bedeutsam, kein numerischer Fehler.
        print("  (C) Std der p(t_k):    kein Signal (bleibt ~1e-17 am Rauschboden)")
        print("       -> Die Uhr bleibt bei dieser Diagonal-Verstimmung exakt")
        print("          gleichverteilt, obwohl die Fidelität (B) bereits zerfällt.\n")
    else:
        print(f"  (C) Std der p(t_k):    p = {p_std:.3f}\n")

    # --- d-Skalierung von (B) -------------------------------------------
    d_werte = [4, 8, 16, 32]
    infid_by_d: dict[int, np.ndarray] = {}
    for d in d_werte:
        arr = np.array([compute_metrics(d, delta)[1] for delta in deltas])
        infid_by_d[d] = arr

    # --- Plots ----------------------------------------------------------
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5))

    # (1) alle drei Größen gegen delta.
    ax1.loglog(deltas, res_arr, "o-", ms=4, label="(A) Residuum $\\|H_{ges}\\,\\Psi\\|$")
    ax1.loglog(deltas, infid_arr, "s-", ms=4, label="(B) max. Infidelität")
    ax1.loglog(deltas, std_arr, "^-", ms=4, label="(C) Std der $p(t_k)$")
    ax1.set_xlabel("Verstimmung $\\delta$")
    ax1.set_ylabel("Fehlermaß")
    ax1.set_title(f"Zusammenbruch der emergenten Zeit (d = {d_standard})")
    ax1.legend(fontsize=9)
    ax1.grid(alpha=0.3, which="both")

    # (2) Infidelität (B) für verschiedene Uhrgrößen d.
    for d in d_werte:
        ax2.loglog(deltas, infid_by_d[d], "o-", ms=3, label=f"d = {d}")
    ax2.set_xlabel("Verstimmung $\\delta$")
    ax2.set_ylabel("max. Infidelität")
    ax2.set_title("Infidelität nach Uhrgröße")
    ax2.legend(fontsize=9)
    ax2.grid(alpha=0.3, which="both")

    fig.tight_layout()
    ausgabe = pathlib.Path(__file__).resolve().parent / "03_verstimmung.png"
    fig.savefig(ausgabe, dpi=120)
    print(f"Grafik gespeichert: {ausgabe}\n")

    # --- Lineare Resonanzstudie für m = 1, 2, 3 -------------------------
    resonance_study(d=d_standard, m_werte=(1, 2, 3))

    plt.show()


if __name__ == "__main__":
    main()
