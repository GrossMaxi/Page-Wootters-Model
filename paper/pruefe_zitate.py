"""Zitations-Abgleich für das Paper — vor jeder Endfassung ausführen.

Prüft (unabhängig vom LaTeX-Build, der solche Fehler teils nicht meldet):
  1. Jeder \\cite-Schlüssel in den .tex-Dateien hat einen \\bibitem in
     main.tex. Erkannt werden \\cite, \\citep, \\citet (auch mit Stern)
     samt bis zu zwei optionalen Argumenten, z. B. \\cite[S.~63]{Key}.
  2. Jeder \\bibitem in main.tex wird mindestens einmal zitiert.
  3. Verbleibende \\pruefen-/\\beleg-Marken im Fließtext werden gelistet.
  4. Falls ein Build-Log angegeben ist (Argument), wird es auf
     "Citation ... undefined" und "There were undefined references"
     durchsucht.

Kommentare: Jede Zeile wird ab dem ersten nicht-escapten % abgeschnitten
(ein auskommentiertes \\cite am Zeilenende zählt also nicht mit).

Ausführen (im Ordner paper/):
    python pruefe_zitate.py [pfad/zum/build.log]
    python pruefe_zitate.py --selbsttest

Exit-Code 1 bei Befund in (1), (2), (4) oder Selbsttest-Fehler.
"""

from __future__ import annotations

import pathlib
import re
import sys

# \cite / \citep / \citet, optional *, bis zu zwei optionale [..]-Argumente.
CITE_PAT = re.compile(r"\\cite[pt]?\*?(?:\[[^\]]*\]){0,2}\{([^}]+)\}")
BIB_PAT = re.compile(r"\\bibitem\{([^}]+)\}")
# Alles ab dem ersten nicht-escapten % entfernen.
COMMENT_PAT = re.compile(r"(?<!\\)%.*")


def strip_comments(text: str) -> str:
    return "\n".join(COMMENT_PAT.sub("", z) for z in text.splitlines())


def extract_cites(text: str) -> list[str]:
    keys: list[str] = []
    for m in CITE_PAT.finditer(strip_comments(text)):
        keys.extend(k.strip() for k in m.group(1).split(","))
    return keys


def selbsttest() -> int:
    """Regressionstest für die Regex und das Kommentar-Abschneiden."""
    probe = "\n".join([
        r"Text \cite{A} mehr Text",
        r"mit Seite \cite[S. 5]{B} weiter",
        r"natbib \citep{C} Ende",
        r"% \cite{D}",
        r"text % \cite{E}",
        r"escaped Prozent 5\% bleibt: \cite{F}",  # F MUSS gefunden werden
    ])
    gefunden = set(extract_cites(probe))
    soll, verboten = {"A", "B", "C", "F"}, {"D", "E"}
    ok = soll <= gefunden and not (verboten & gefunden)
    print(f"Selbsttest: gefunden = {sorted(gefunden)}")
    print(f"  erwartet: {sorted(soll)} ja / {sorted(verboten)} nein")
    print(f"  Ergebnis: {'BESTANDEN' if ok else 'FEHLGESCHLAGEN'}")
    return 0 if ok else 1


def main() -> int:
    if "--selbsttest" in sys.argv:
        return selbsttest()
    # Selbsttest läuft immer mit — ein Skript mit kaputter Regex, das
    # "sauber" meldet, wäre schlimmer als keines.
    if selbsttest() != 0:
        print("ABBRUCH: Selbsttest fehlgeschlagen, Ergebnisse unzuverlässig.")
        return 1
    print()

    hier = pathlib.Path(__file__).resolve().parent
    tex_dateien = sorted(hier.glob("*.tex"))
    haupt = hier / "main.tex"

    cites: dict[str, list[str]] = {}
    for f in tex_dateien:
        for key in extract_cites(f.read_text()):
            cites.setdefault(key, []).append(f.name)

    bibitems = set(BIB_PAT.findall(strip_comments(haupt.read_text())))

    fehler = False

    print("(1) \\cite ohne \\bibitem:")
    ohne_eintrag = {k: v for k, v in cites.items() if k not in bibitems}
    if ohne_eintrag:
        fehler = True
        for k, orte in sorted(ohne_eintrag.items()):
            print(f"    FEHLER: {k}  (in {', '.join(sorted(set(orte)))})")
    else:
        print("    keine — alle zitierten Schlüssel haben einen Eintrag.")

    print("(2) \\bibitem ohne Zitat:")
    unzitiert = bibitems - set(cites)
    if unzitiert:
        fehler = True
        for k in sorted(unzitiert):
            print(f"    FEHLER: {k}")
    else:
        print("    keine — alle Einträge werden zitiert.")

    print("(3) Verbleibende \\pruefen-/\\beleg-Marken im Fließtext:")
    treffer = False
    for f in tex_dateien:
        for i, zeile in enumerate(f.read_text().splitlines(), 1):
            aktiv = COMMENT_PAT.sub("", zeile)
            if ("\\pruefen" in aktiv or "\\beleg" in aktiv) \
               and "newcommand" not in aktiv:
                print(f"    {f.name}:{i}: {zeile.strip()[:70]}")
                treffer = True
    if not treffer:
        print("    keine.")

    log_args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if log_args:
        log = pathlib.Path(log_args[0]).read_text(errors="replace")
        print(f"(4) Log-Prüfung ({log_args[0]}):")
        undef = [z for z in log.splitlines()
                 if ("Citation" in z and "undefined" in z)
                 or "There were undefined references" in z]
        if undef:
            fehler = True
            for z in undef:
                print(f"    FEHLER: {z.strip()}")
        else:
            print("    keine undefinierten Zitate/Referenzen im Log.")
    else:
        print("(4) Kein Build-Log angegeben — Log-Prüfung übersprungen.")

    print("\nErgebnis:", "FEHLER GEFUNDEN" if fehler else "sauber")
    return 1 if fehler else 0


if __name__ == "__main__":
    raise SystemExit(main())
