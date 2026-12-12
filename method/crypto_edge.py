#!/usr/bin/env python3
"""Pool every graded crypto plan (grades/crypto/*.json, written by grade_plans.py --crypto) and
say whether the zones have an edge: expected R net of fees, against random control zones.

Usage: python3 method/crypto_edge.py [--since YYYY-MM-DD] [--out reviews/crypto/edge-latest.md]

Read by the weekly crypto review (crypto.md 8). Rules for reading it:
- E[R] neto = average R of the resolved zones (worked = tp1 distance / stop distance, failed =
  -1) minus round-trip fees (0.06 %) in R. Untouched, broken and no-trigger zones are not trades.
- "± " is 2 standard errors. A difference smaller than that is noise: do not change the method
  on it. Under 20 resolved zones a row is grey (·) and is not a reason to change anything.
- Control = the same zone moved 0.3-2 % at random (grade_plans.control_zone). Plan minus control
  is the edge of WHERE the agent puts its zones. Only grades from 2026-12-12 on carry controls,
  unless the older days were re-graded.
"""
import glob
import io
import json
import math
import sys

COST_RT = 0.0006


def rnet(z):
    if z.get("outcome") not in ("worked", "failed") or z.get("stop") is None:
        return None
    if z.get("rNet") is not None:
        return z["rNet"]
    risk = abs(z["entry"] - z["stop"])
    if not risk:
        return None
    r = abs(z["target"] - z["entry"]) / risk if z["outcome"] == "worked" else -1.0
    return r - z["entry"] * COST_RT / risk


def load(since):
    plan, ctrl = [], []
    for f in sorted(glob.glob("grades/crypto/*.json")):
        day = f[-15:-5]
        if since and day < since:
            continue
        g = json.load(io.open(f, encoding="utf-8"))
        for run in g.get("runs", []):
            for sym, ins in (run.get("instruments") or {}).items():
                for z in ins.get("zones") or []:
                    plan.append(dict(z, sym=sym, run=run.get("run"), day=day))
                for z in ins.get("control") or []:
                    ctrl.append(dict(z, sym=sym, run=run.get("run"), day=day))
    return plan, ctrl


def stats(zs):
    n = len(zs)
    rs = [x for x in (rnet(z) for z in zs) if x is not None]
    k = len(rs)
    unt = sum(1 for z in zs if z.get("outcome") == "untouched")
    win = sum(1 for z in zs if z.get("outcome") == "worked")
    mean = sum(rs) / k if k else None
    se = math.sqrt(sum((x - mean) ** 2 for x in rs) / (k - 1) / k) if k > 1 else None
    return {"n": n, "res": k, "untouched": unt, "win": win, "mean": mean, "se": se}


def fmt(s):
    grey = " ·" if s["res"] < 20 else ""
    er = "·" if s["mean"] is None else "%+.2fR" % s["mean"] + ("" if s["se"] is None else " ± %.2f" % (2 * s["se"]))
    wr = "·" if not s["res"] else "%d%%" % round(100 * s["win"] / s["res"])
    unt = "·" if not s["n"] else "%d%%" % round(100 * s["untouched"] / s["n"])
    return "| %d | %s | %d | %s | %s%s |" % (s["n"], unt, s["res"], wr, er, grey)


def bucket(d):
    if d is None:
        return "sin dato"
    return "dentro" if d == 0 else "< 0.5 %" if d < 0.5 else "0.5-1 %" if d < 1 else "1-2 %" if d < 2 else "2-3 %" if d < 3 else "> 3 %"


def new_aplus(z):
    """The crypto A+ of 2026-12-12 (crypto.md 1c), applied after the fact to any zone."""
    fam_ok = z.get("family") in ("reversion", "continuation")
    d = z.get("distPct")
    return fam_ok and z.get("vs24h") == "with" and z.get("tcl") != "contra" and (d is None or d <= 2)


def main():
    since = None
    out = None
    a = sys.argv[1:]
    if "--since" in a:
        since = a[a.index("--since") + 1]
    if "--out" in a:
        out = a[a.index("--out") + 1]
    plan, ctrl = load(since)
    head = "| | zonas | sin tocar | resueltas | acierto | E[R] neto |\n|---|---|---|---|---|---|"
    L = ["# Ventaja de las zonas cripto", "",
         "Generado por `method/crypto_edge.py`%s. E[R] neto de comisiones (0.06 %% ida y vuelta), ± 2 errores tipicos. "
         "`·` = menos de 20 resueltas: no decidir con eso." % (" desde " + since if since else ""), "",
         "## Plan contra control", "", head,
         "| plan | " + fmt(stats(plan))[2:],
         "| control al azar | " + fmt(stats(ctrl))[2:]]
    sp, sc = stats(plan), stats(ctrl)
    if sp["mean"] is not None and sc["mean"] is not None and sp["se"] and sc["se"]:
        diff = sp["mean"] - sc["mean"]
        band = 2 * math.sqrt(sp["se"] ** 2 + sc["se"] ** 2)
        verdict = "ventaja" if diff > band else "peor que el azar" if diff < -band else "sin diferencia (ruido)"
        L.append("")
        L.append("Plan menos control: %+.2fR ± %.2f · %s." % (diff, band, verdict))
    elif not ctrl:
        L.append("")
        L.append("Sin zonas de control todavia: las califica grade_plans.py desde el 2026-12-12.")
    groups = [
        ("Por grado", lambda z: z.get("grade")),
        ("A+ con la regla del 2026-12-12 (a favor de las 24 h, sin Trend Checklist en contra, a <= 2 %)", lambda z: "cumple" if new_aplus(z) else "no cumple"),
        ("Por familia", lambda z: z.get("family")),
        ("Contra el movimiento de 24 h", lambda z: z.get("vs24h")),
        ("Trend Checklist", lambda z: z.get("tcl") or "sin dato"),
        ("24 h + Trend Checklist", lambda z: "%s · %s" % (z.get("vs24h"), z.get("tcl") or "sin dato")),
        ("Distancia al precio del plan", lambda z: bucket(z.get("distPct"))),
        ("Corrida", lambda z: (z.get("run") or "").rsplit("-", 1)[-1]),
        ("Simbolo", lambda z: z.get("sym")),
    ]
    for title, key in groups:
        L += ["", "## " + title, "", head]
        keys = {}
        for z in plan:
            keys.setdefault(str(key(z)), []).append(z)
        for k in sorted(keys, key=lambda k: -len(keys[k])):
            L.append("| %s | " % k + fmt(stats(keys[k]))[2:])
    txt = "\n".join(L) + "\n"
    if out:
        io.open(out, "w", encoding="utf-8", newline="\n").write(txt)
    print(txt)
    return 0


if __name__ == "__main__":
    sys.exit(main())
