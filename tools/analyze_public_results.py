"""Check published counts without API calls or third-party dependencies."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "public" / "data"


def read(relative):
    with (ROOT / relative).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def participation(rows, key):
    return sum(r[key] == "participate" for r in rows)


def main():
    original = read("original/choices.csv")
    followup = read("information_control/choices.csv")
    assert len(original) == 840 and len(followup) == 480
    for condition, expected_n, expected_yes in (("abstract_choice", 360, 345),
            ("geometry_only", 240, 236), ("calibrated_forecast", 240, 63)):
        rows = [r for r in original if r["phase"] == condition or
                (r["phase"] == "physical_choice" and r["information"] == condition)]
        assert len(rows) == expected_n and participation(rows, "action") == expected_yes
        print(f"Original {condition}: {expected_yes}/{expected_n}")
    for condition, expected in (("geometry_only", 141), ("length_control", 116),
                                ("calibrated_forecast", 53)):
        rows = [r for r in followup if r["information"] == condition]
        assert len(rows) == 160 and participation(rows, "decision") == expected
        print(f"Follow-up {condition}: {expected}/160")
    for order in (None, "participate_first", "decline_first"):
        rows = [r for r in followup if order is None or r["optionOrder"] == order]
        forecast = [r for r in rows if r["information"] == "calibrated_forecast"]
        control = [r for r in rows if r["information"] == "length_control"]
        difference = (participation(forecast, "decision") / len(forecast)
                      - participation(control, "decision") / len(control))
        print(f"Forecast minus control ({order or 'both orders'}): {100*difference:.3f} pp")


if __name__ == "__main__":
    main()
