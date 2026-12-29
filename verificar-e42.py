"""Comprueba las rondas archivadas de E4.2 con la biblioteca estándar."""
import json
from pathlib import Path
from statistics import median

ROOT = Path(__file__).resolve().parent / "evidencias" / "13-diciembre-e42"


def read(path):
    return json.loads((ROOT / path).read_text())


def batch(mode, index):
    return {row["Name"]: row for row in read(f"runs/{mode}-{index}.json")}


def fingerprint(row):
    return tuple(row[key] for key in ("N", "OK", "Workers", "Repeats"))


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def main():
    report = read("report.json")
    reference = batch("A", 0)
    for mode in "ADFR":
        rounds = [batch(mode, index) for index in range(6)]
        for label, recorded in report["rows"].items():
            rows = [run[label] for run in rounds]
            require(all(fingerprint(row) == fingerprint(reference[label]) for row in rows),
                    f"Discrepancia en las respuestas de {mode}/{label}")
            if label != "chess":
                require(all(row["Hash"] == reference[label]["Hash"] for row in rows),
                        f"Discrepancia en las huellas de {mode}/{label}")
            samples = [row["NS"] / 1e6 for row in rows]
            require(samples == recorded["samples"][mode]
                    and median(samples) == recorded["ms"][mode],
                    f"Discrepancia en los tiempos de {mode}/{label}")
        totals = [sum(run[label]["NS"] for label in reference) / 1e6 for run in rounds]
        require(totals == report["total"]["samples"][mode]
                and median(totals) == report["total"]["ms"][mode],
                f"Discrepancia en los tiempos totales de {mode}")
    print(f"24 rondas verificadas, {report['cases']} casos por ronda.")


if __name__ == "__main__":
    main()
