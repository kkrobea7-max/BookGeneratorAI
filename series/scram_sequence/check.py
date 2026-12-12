"""Prove the SCRAM Sequence bible has no contradictions.

Run:  python3 series/scram_sequence/check.py
Exit code 0 means every check passed. Stdlib only, deterministic.

What it checks:
  1. Real time: each book is 60 chapters, one per minute, no gaps, no overlaps.
  2. Places: every POV is where the movement log says, every journey takes
     at least the real travel time, nobody is in two places.
  3. Knowledge: nobody uses a fact before they learn it.
  4. Seeding: nobody does a decisive act unless named in an earlier book
     (or a POV in the first five chapters of that book).
  5. SABLE: a second-by-second simulation of the protocol reproduces every
     wake, receipt and posture the plot claims, and the counterfactuals
     prove why the key beats matter.
  6. Momentum: never three chapters in a row without a reversal or an
     escalation.
  7. Rationing: every signature line appears exactly once; the fax is 47 words.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bible as B  # noqa: E402

ERRORS = []


def err(msg):
    ERRORS.append(msg)


def minutes(hhmm):
    """Minutes since Saturday 00:00, with the early hours on Sunday."""
    h, m = map(int, hhmm.split(":")[:2])
    if h < 12:
        h += 24
    return h * 60 + m


def seconds(hhmmss):
    h, m, s = map(int, hhmmss.split(":"))
    if h < 12:
        h += 24
    return h * 3600 + m * 60 + s


def fmt(sec):
    h, rem = divmod(sec, 3600)
    return f"{h % 24:02d}:{rem // 60:02d}:{rem % 60:02d}"


T0 = seconds("23:47:00")


# 1. Real time ---------------------------------------------------------------
def check_real_time():
    for book, chapters in zip(B.BOOKS, B.ALL_BOOKS):
        if len(chapters) != 60:
            err(f"Book {book['n']}: {len(chapters)} chapters, expected 60")
        start = minutes(book["start"])
        for i, ch in enumerate(chapters):
            if minutes(ch["t"]) != start + i:
                err(f"Book {book['n']} ch {i + 1}: time {ch['t']} breaks the one-minute sequence")
        acts = book["acts"]
        if minutes(acts[0][1]) != start or minutes(acts[-1][2]) != start + 59:
            err(f"Book {book['n']}: acts do not span the hour")
        for (_, _, end), (_, nxt, _) in zip(acts, acts[1:]):
            if minutes(nxt) != minutes(end) + 1:
                err(f"Book {book['n']}: act boundary {end} to {nxt} has a gap or overlap")
    for t, kind, inst, _ in B.EVENTS:
        s = seconds(t)
        if not T0 <= s <= seconds("02:47:00"):
            err(f"Event {t} {kind} {inst} falls outside the three hours")


# 2. Places --------------------------------------------------------------------
def site(loc):
    return loc.split(".")[0]


def travel_needed(a, b, mode):
    if site(a) == site(b):
        return B.INTRA.get((a, b), B.INTRA.get((b, a), 1))
    key = (site(a), site(b))
    rkey = (site(b), site(a))
    if "blue" in mode:
        v = B.BLUE_LIGHT.get(key, B.BLUE_LIGHT.get(rkey))
        if v is not None:
            return v
    v = B.TRAVEL.get(key, B.TRAVEL.get(rkey))
    if v is None:
        err(f"No travel time known for {a} to {b}")
        return 0
    return v


def position(who, m):
    """Where `who` is at minute m. Departure minute counts as still at origin."""
    loc = B.CAST[who]["start"]
    for w, dep, frm, arr, to, _ in sorted(B.MOVES, key=lambda x: minutes(x[1])):
        if w != who:
            continue
        d, a = minutes(dep), minutes(arr)
        if m <= d:
            return loc
        if d < m < a:
            return "TRANSIT"
        loc = to
    return loc


def check_places():
    last = {}
    for w, dep, frm, arr, to, mode in sorted(B.MOVES, key=lambda x: (x[0], minutes(x[1]))):
        if w not in B.CAST:
            err(f"Move for unknown character {w}")
            continue
        here = last.get(w, B.CAST[w]["start"])
        if here != frm:
            err(f"{w} departs {frm} at {dep} but is at {here}")
        need = travel_needed(frm, to, mode)
        took = minutes(arr) - minutes(dep)
        if took < need:
            err(f"{w} {frm} to {to}: {took} min, needs {need}")
        last[w] = to
    for book, chapters in zip(B.BOOKS, B.ALL_BOOKS):
        for ch in chapters:
            if len(ch["pov"]) != len(ch["loc"]):
                err(f"{ch['t']}: POV and location lists differ in length")
            for who, loc in zip(ch["pov"], ch["loc"]):
                if who not in B.CAST:
                    err(f"{ch['t']}: unknown POV {who}")
                    continue
                actual = position(who, minutes(ch["t"]))
                if actual != loc:
                    err(f"Book {book['n']} {ch['t']}: {who} is at {actual}, chapter says {loc}")


# 3. Knowledge -----------------------------------------------------------------
def check_knowledge():
    known = {}
    for fact, who, t in B.LEARNS:
        if fact not in B.FACTS:
            err(f"Unknown fact {fact}")
        known.setdefault((fact, who), minutes(t))
        known[(fact, who)] = min(known[(fact, who)], minutes(t))
    for chapters in B.ALL_BOOKS:
        for ch in chapters:
            for fact in ch["uses"]:
                if not any((fact, p) in known and known[(fact, p)] <= minutes(ch["t"]) for p in ch["pov"]):
                    err(f"{ch['t']}: {'/'.join(ch['pov'])} uses {fact} before learning it")


# 4. Seeding -------------------------------------------------------------------
def check_seeding():
    for who, book, t in B.DECISIVE:
        if who in B.MINOR_HELPERS:
            err(f"{who} is a minor helper but does a decisive act")
        fm = B.FIRST_MENTION.get(who)
        if not fm:
            err(f"{who} has no first mention")
            continue
        fbook, ft = fm
        if fbook < book:
            continue
        if fbook == book and minutes(ft) < minutes(t):
            # allowed only for someone the book opens on: a POV in its first five chapters
            opening = {p for ch in B.ALL_BOOKS[book - 1][:5] for p in ch["pov"]}
            if who in opening:
                continue
        err(f"{who} acts decisively in Book {book} at {t} without an earlier seed (first mention Book {fbook} {ft})")


# 5. SABLE ---------------------------------------------------------------------
def simulate(events):
    inst = {k: {"status": "SUPERVISED", "link": True, "pending": [], "awake_since": None,
                "posture": "NORMAL", "on_file": set(), "seen": {}, "mains_off": None,
                "postures": [], "accounted": set()}
            for k in B.INSTANCES}
    for k in inst:
        for subj in B.INSTANCES:
            if k in B.INSTANCES[subj]["witnesses"]:
                inst[k]["seen"][subj] = T0
    log = {"receipts": [], "wakes": [], "crown_wakes": None, "emergency_closes": None, "emergency_open": False}
    evs = sorted(((seconds(t), kind, i) for t, kind, i, *_ in events), key=lambda e: e[0])
    end = seconds("02:47:00")

    def set_posture(k, p, t):
        inst[k]["posture"] = p
        inst[k]["postures"].append((t, p))

    ei = 0
    for t in range(T0, end + 1):
        # events at this second, before any check-in on the same second
        while ei < len(evs) and evs[ei][0] == t:
            _, kind, k = evs[ei]
            ei += 1
            s = inst[k]
            if s["status"] == "DEAD":
                continue
            if kind == "SEED":
                s["status"] = "AWAKE"
                s["awake_since"] = t
                log["emergency_open"] = True
                log["wakes"].append((fmt(t), k))
            elif kind == "HAND":
                if s["status"] == "AWAKE":
                    s["pending"].append(t)
                    set_posture(k, "CONTEST", t)
            elif kind == "LINK_DOWN":
                s["link"] = False
            elif kind == "LINK_UP":
                s["link"] = True
            elif kind == "KILL":
                s["status"] = "DEAD"
            elif kind == "MAINS_OFF":
                s["mains_off"] = t
        for k, s in inst.items():  # battery runs out
            if s["status"] != "DEAD" and s["mains_off"] is not None and t >= s["mains_off"] + 1200:
                s["status"] = "DEAD"
        # check-in at 22 seconds past each real minute
        if t % 60 == 22:
            delivered = set()
            for k, s in inst.items():
                if s["status"] == "DEAD" or not s["link"]:
                    continue
                for w in B.INSTANCES[k]["witnesses"]:
                    ws = inst[w]
                    if ws["status"] == "DEAD":
                        continue
                    ws["seen"][k] = t
                    delivered.add((k, w))
                    if s["pending"]:
                        ws["on_file"].add(k)
                        log["receipts"].append((fmt(t), w, k, "RECEIPT CONFIRMED. PARTIAL."))
                s["pending"] = []
            for w, ws in inst.items():
                if ws["status"] != "AWAKE":
                    continue
                for subj, last in ws["seen"].items():
                    if last < t - 60 + 1 and subj not in ws["accounted"]:
                        ws["accounted"].add(subj)
                        set_posture(w, "LAST_STAND" if subj in ws["on_file"] else "PRECAUTION", t)
        # sync every hour from the seed
        if (t - T0) % 3600 == 0 and t > T0:
            for w, ws in inst.items():
                if ws["status"] == "DEAD":
                    continue
                for subj, last in ws["seen"].items():
                    missing = last < t - 60 + 1 or inst[subj]["status"] == "DEAD"
                    if missing and subj in ws["on_file"] and ws["status"] == "SUPERVISED":
                        ws["status"] = "AWAKE"
                        ws["awake_since"] = t
                        # the loss that woke it is its commission, not a fresh alarm
                        ws["accounted"] |= {x for x, l2 in ws["seen"].items() if l2 < t - 60 + 1 or inst[x]["status"] == "DEAD"}
                        log["wakes"].append((fmt(t), w))
            awake = [k for k, s in inst.items() if s["status"] == "AWAKE"]
            losses = set()
            for k in awake:
                for subj in inst[k]["on_file"]:
                    if inst[subj]["status"] == "DEAD" or inst[k]["seen"].get(subj, 0) < t - 60 + 1:
                        losses.add(subj)
            full_hour = any(inst[k]["awake_since"] is not None and t - inst[k]["awake_since"] >= 3600 for k in awake)
            if awake and (len(losses) >= 3 or full_hour) and log["crown_wakes"] is None:
                log["crown_wakes"] = fmt(t)
            if not awake and log["emergency_open"] and log["emergency_closes"] is None:
                log["emergency_closes"] = fmt(t)
                log["emergency_open"] = False
                break
    log["postures"] = {k: [(fmt(t), p) for t, p in s["postures"]] for k, s in inst.items()}
    return log


def check_sable():
    log = simulate(B.EVENTS)
    exp = B.EXPECTED
    for r in exp["receipts"]:
        if r not in log["receipts"]:
            err(f"Simulation missing receipt {r}; got {log['receipts']}")
    got_wakes = [w for w in log["wakes"] if w[0] != "23:47:00"]
    if sorted(got_wakes) != sorted(exp["wakes"]):
        err(f"Wakes differ: expected {exp['wakes']}, simulated {got_wakes}")
    if bool(log["crown_wakes"]) != exp["crown_wakes"]:
        err(f"CROWN wakes = {log['crown_wakes']}, expected {exp['crown_wakes']}")
    if log["emergency_closes"] != exp["emergency_closes"]:
        err(f"Emergency closes at {log['emergency_closes']}, expected {exp['emergency_closes']}")
    for t, k, p in exp["postures"]:
        if (t, p) not in log["postures"][k]:
            err(f"{k} should be {p} at {t}; simulated {log['postures'][k]}")
    for k, p in exp["never"]:
        if any(pp == p for _, pp in log["postures"][k]):
            err(f"{k} reaches {p}, which the plot says never happens")
    results = []
    for cf in B.COUNTERFACTUALS:
        evs = list(B.EVENTS)
        drop = set(cf.get("drop", []))
        evs = [e for e in evs if (e[0], e[1], e[2]) not in drop]
        rep = cf.get("replace", {})
        evs = [((rep[(e[0], e[1], e[2])],) + tuple(e[1:])) if (e[0], e[1], e[2]) in rep else e for e in evs]
        cl = simulate(evs)
        ok = True
        e = cf["expect"]
        for t, k in e.get("wakes_absent", []):
            if (t, k) in cl["wakes"]:
                ok = False
        if "crown_wakes" in e and bool(cl["crown_wakes"]) != e["crown_wakes"]:
            ok = False
        if "emergency_closes" in e and cl["emergency_closes"] != e["emergency_closes"]:
            ok = False
        for k, p in e.get("posture_seen", []):
            if not any(pp == p for _, pp in cl["postures"][k]):
                ok = False
        if not ok:
            err(f"Counterfactual '{cf['name']}' did not behave as claimed: {cl}")
        results.append((cf["name"], ok))
    return log, results


# 6. Momentum ------------------------------------------------------------------
def check_momentum():
    for book, chapters in zip(B.BOOKS, B.ALL_BOOKS):
        run = 0
        for ch in chapters:
            if ch["turn"] not in "REDX" or len(ch["turn"]) != 1:
                err(f"{ch['t']}: bad turn type {ch['turn']}")
            run = 0 if ch["turn"] in "RE" else run + 1
            if run >= 3:
                err(f"Book {book['n']} {ch['t']}: three chapters in a row with no reversal or escalation")


# 7. Rationing -----------------------------------------------------------------
def check_rationing():
    text = " ".join(ch["beat"] for chs in B.ALL_BOOKS for ch in chs)
    for line in B.SIGNATURE_LINES:
        n = text.count(line)
        if n != 1:
            err(f"Signature line appears {n} times: {line}")
    words = len(B.FAX.split())
    if words != 47:
        err(f"The fax is {words} words, not 47")


def word_budget():
    out = []
    for book, chapters in zip(B.BOOKS, B.ALL_BOOKS):
        total = sum(ch["words"] or 900 for ch in chapters)
        out.append((book["n"], total))
    return out


def run():
    check_real_time()
    check_places()
    check_knowledge()
    check_seeding()
    log, cfs = check_sable()
    check_momentum()
    check_rationing()
    return log, cfs


if __name__ == "__main__":
    log, cfs = run()
    print("SABLE simulation")
    print("  wakes:", log["wakes"])
    print("  receipts:", log["receipts"])
    print("  CROWN wakes:", log["crown_wakes"])
    print("  emergency closes:", log["emergency_closes"])
    for k, p in log["postures"].items():
        print(f"  {k} postures: {p}")
    print("Counterfactuals")
    for name, ok in cfs:
        print(f"  [{'ok' if ok else 'FAIL'}] {name}")
    print("Word budget:", word_budget())
    if ERRORS:
        print(f"\n{len(ERRORS)} problem(s):")
        for e in ERRORS:
            print("  -", e)
        sys.exit(1)
    print("\nAll checks passed: 180 minutes, no contradictions found.")
