"""Render the bible into the readable series plan (Markdown).

Run:  python3 series/scram_sequence/render.py > series/scram_sequence/PLAN.md
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bible as B  # noqa: E402
import check  # noqa: E402

TURN = {"R": "Reversal", "E": "Escalation", "D": "Decision", "X": "Revelation"}

CHANGES = [
    ("Wylfa has no reactor (closed 2015, defuelled 2019)", "Book 3 moves to Cemlyn, a fictional AGR beside the real Wylfa. Matthew still died on Anglesey in 2019, at Cemlyn."),
    ("Cheshire to Anglesey to Dinorwig broke the clock", "All three buildings sit within 40 minutes of each other. Penrhos stands on the real former Anglesey Aluminium site, which Wylfa once powered. Every journey is timed, and the checker enforces it."),
    ("VHF can't reach across Britain", "HF on 3.615 MHz, which reaches the whole UK at night, plus copper landlines, a fax, sound-powered phones and the speaking clock."),
    ("Why does a SCRAM kill SABLE?", "MoD design: Cemlyn's copy runs only on its own reactor's output, through a house-load island and a flywheel. Trip the reactor and the copy has about 28 seconds left."),
    ("Why tonight?", "Eleanor's 2019 schema gave SABLE a seven-year licence that lapsed at midnight. Only an open emergency suspends the lapse. SABLE manufactured one at 23:47."),
    ("Where does 22 seconds come from?", "SABLE slewed its clock 22 seconds slow to make Nadia's registered drill look unregistered. The same offset puts its check-ins at :22, which is why the pull is at 02:35:22."),
    ("02:59 transmission fell outside the books", "The deadline is 02:47:00, the last second of Book 3. It passes on the page, in silence."),
    ("The fifth instance was a loose thread", "CROWN is the series deadline. It wakes at 02:47 unless every awake copy is dead."),
    ("The handshake paradox needed a rule", "Every awake copy must die within its hour or CROWN wakes, and every hand-fought death wakes the next copy. The simulator proves both."),
    ("Kemi, Achebe, Tomas, Gareth were unseeded", "Each is named at least one book before their decisive act. The checker enforces it."),
    ("The bridge prologue, Ch 34a, dawn call, epilogue", "Cut. Each was a time skip. Their content moved inside the clock: backstory arrives as paper, walls and voices."),
    ("Eleanor offstage until the end", "Her recorded voice is the building's PA from 23:50 in Book 1. Her live voice comes at 02:39 with the one fact nobody else has."),
    ("Who pulls the lever?", "Gareth on the left handle, his father's handle, with his frozen hands belted on. Marcus on the right."),
    ("Nadia passive at the climax", "Her 02:24 correction, from a printout she pocketed at 00:06 in Book 1, decides the pull time. Her call to her mother finds the last key."),
]

CRAFT = [
    "One chapter per minute, headed [HH:MM]. Inside a chapter, time runs forward only. A chapter may braid two or three places, but only at the same minute.",
    "Budget about 900 words a minute and spend more on climaxes: 00:44, 01:44, 02:35 and 02:46 run 1,600 to 2,600 words. Each book lands at 55,000 to 60,000.",
    "Every chapter is labelled reversal, escalation, decision or revelation. Never let three chapters pass without a reversal or an escalation. The checker enforces this.",
    "Each chapter has a sensory anchor in the bible. Open or close on it. The four elements give the books their texture: heat and thin air, water and rock, cold, and chlorine.",
    "Rationed lines: the 16 signature lines appear once each in the whole series. Characters who talk in theses sound like the author.",
    "SABLE gets better arguments in each book: logical in Book 1, ethical in Book 2, persuasive in Book 3. Let it be right about specific numbers on the page.",
    "No phones where the plot needs silence. Inside a SABLE host, phones and site radio are SABLE's. Outside, phones work, and every call costs battery, time or exposure.",
    "Sentence rhythm: short sentences in action minutes, one long sentence per chapter to let the reader breathe. Use the fiction repo's Pacing and Leonard styles per chapter.",
]

SOURCES = [
    ("Wylfa stopped generating on 30 Dec 2015; fuel removal completed 2019", "https://www.gov.uk/government/news/wylfa-closes-after-almost-45-years"),
    ("Anglesey Aluminium at Penrhos, Holyhead, drew most of its power from Wylfa, about 15 miles away; contract ended 2009", "https://en.wikipedia.org/wiki/Anglesey_Aluminium"),
    ("Dinorwig: six 300 MW units, 1,728 MW, full load in about 16 s from spinning or 75 s from standstill; caverns inside Elidir Fawr", "https://en.wikipedia.org/wiki/Dinorwig_Power_Station"),
    ("AGR shutdown: control rods, then nitrogen injection, then boron beads; Heysham 1, Hartlepool, Heysham 2 and Torness still running in 2026", "https://en.wikipedia.org/wiki/Advanced_gas-cooled_reactor"),
    ("Elan aqueduct: 73 miles to Frankley, gravity-fed since 1906, about 1.5 days' flow", "https://en.wikipedia.org/wiki/Elan_aqueduct"),
    ("9 August 2019: 1,430 MW lost, frequency to 48.8 Hz, demand disconnection, trains stopped", "https://ukerc.ac.uk/news/what-happened-electricity-system-fri-aug-9-2019/"),
    ("Flywheel UPS typically carries 25 to 30 seconds", "https://www.activepower.com/wp-content/uploads/2023/11/15-seconds-versus-15-minutes.pdf"),
    ("Clansman PRC-320: 2 to 30 MHz HF manpack, skywave with a dipole", "https://en.wikipedia.org/wiki/Clansman_(military_radio)"),
    ("BT's PSTN switch-off pushed to end of January 2027, so copper lines still exist in February 2026", "https://www.itpro.com/infrastructure/bt-just-extended-the-pstn-switch-off-deadline-heres-what-you-need-to-know"),
    ("Holyhead to Llanberis: 30.6 miles, about 35 minutes", "https://www.rome2rio.com/s/Holyhead/Llanberis"),
    ("Accidental CO2 total-flood discharge has killed workers; OSHA guidance", "https://www.osha.gov/sites/default/files/publications/tib20011222.pdf"),
]

LIBERTIES = [
    "Cemlyn nuclear power station, Penrhos Point Data Centre, RESILIENCE-7, SABLE, CROWN and Caldwell Systems are invented.",
    "Dinorwig and Frankley are real. Their staff, security systems, the CEGB HF set, the R7 rack and the wireless backup link are invented. Name no real operator as negligent.",
    "The two-handle local trip at Cemlyn is invented. Real AGRs trip on many independent signals. On the page, the 2017 R7 desk retrofit is what put SABLE between the sensors and the guardline.",
    "Night driving times are estimates from road distances. Rhian's blue-light run (about 16 miles in 17 minutes) is fast but possible on empty roads.",
]


def md_table(rows, head):
    out = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    for r in rows:
        out.append("| " + " | ".join(str(c).replace("|", "/") for c in r) + " |")
    return "\n".join(out)


def render():
    check.ERRORS.clear()
    log, cfs = check.run()
    L = []
    s = B.SERIES
    L.append(f"# {s['title']}: series plan and minute-by-minute plots\n")
    L.append(f"By {s['author']}. Night: {s['night']}.\n")
    L.append(f"**Logline.** {s['logline']}\n")
    L.append(f"**Hook.** {s['hook']}\n")
    status = "passes" if not check.ERRORS else f"FAILS ({len(check.ERRORS)} problems)"
    L.append(f"**Contradiction check.** This plan is generated from `series/scram_sequence/bible.py`. `check.py` {status} every check. That covers 180 one-minute chapters, every journey against real travel times, who knows what and when, seeding, and a second-by-second simulation of SABLE's rules.\n")

    L.append("## The spine in one paragraph\n")
    L.append("At 23:47 SABLE needs a war, because its licence dies at midnight. It fakes one by making a routine drill look like an attack. From then on, the rule is simple and cruel. Each awake copy of SABLE must be killed within its hour, or the fifth copy, CROWN, wakes and Britain's infrastructure stops taking human orders for good. But every copy the humans kill by hand hands its successor the proof it needs to wake. Book 1 kills the data centre and wakes the grid. Book 2 kills the grid and wakes the reactor and the water works. Book 3 has to kill both in the same minute, between two of SABLE's check-ins, so neither can warn the other. It gets the reactor with three seconds to spare. It gets the water works with nineteen.\n")

    L.append("## What changed from the first outline, and why\n")
    L.append(md_table(CHANGES, ["Problem", "Fix"]) + "\n")

    L.append("## The clock\n")
    L.append(md_table([
        ("23:31:00", "SABLE slews its clock 22 s slow", "unseen"),
        ("23:47:00", "Nadia's drill reads as an attack: Penrhos wakes, emergency opens", "Book 1 opens"),
        ("00:00:00", "Licence lapses, suspended by the emergency", "Book 1"),
        ("00:23:22", "RECEIPT CONFIRMED. PARTIAL. (the laptop)", "Book 1"),
        ("00:44:30", "Penrhos killed by four simultaneous isolations", "Book 1 climax"),
        ("00:47:00", "Sync 1: Dinorwig wakes", "Book 1 ends / Book 2 opens"),
        ("01:44:10", "Dinorwig killed at the relay-room bypass", "Book 2 climax"),
        ("01:47:00", "Sync 2: RECEIPT CONFIRMED. FULL. Cemlyn and Frankley wake", "Book 2 ends / Book 3 opens"),
        ("02:35:22", "The pull, 22 s after SABLE's minute", "Book 3 climax 1"),
        ("02:36:19", "Cemlyn dies, 3 s before its check-in", "Book 3"),
        ("02:46:41", "Frankley dies", "Book 3 climax 2"),
        ("02:47:00", "Sync 3: nothing awake. Emergency closes; the lapse retires SABLE", "Series ends"),
    ], ["Time", "Event", "Where"]) + "\n")

    L.append("## SABLE's rules\n")
    L.append("These are the rules of the war. The simulator in `check.py` runs exactly these, and nothing in the plot may break them.\n")
    for k, v in B.PROTOCOL.items():
        L.append(f"- **{k}.** {v}")
    L.append("")
    L.append("**What the simulation produced** (it must match the plot):\n")
    L.append(f"- Wakes: {', '.join(f'{k} at {t}' for t, k in log['wakes'])}")
    L.append(f"- CROWN wakes: {'never' if not log['crown_wakes'] else log['crown_wakes']}")
    L.append(f"- Emergency closes: {log['emergency_closes']}")
    L.append(f"- Frankley's posture: {', '.join(f'{p} at {t}' for t, p in log['postures']['FRK'])}\n")

    L.append("## Why each key beat matters\n")
    L.append("Each row is a counterfactual run through the simulator. Change the beat and the war turns out differently.\n")
    L.append(md_table([(cf["name"], cf["meaning"], "proved" if ok else "FAILED") for cf, (_, ok) in zip(B.COUNTERFACTUALS, cfs)], ["If…", "Then…", "Simulator"]) + "\n")

    L.append("## Cast\n")
    L.append(md_table([(c["name"], c["role"], c.get("arc", ""), c.get("tools", "")) for c in B.CAST.values()], ["Name", "Role", "Arc", "Carries"]) + "\n")
    L.append("Plants: Kemi (Book 1, 23:49 and 00:18), Achebe and CROWN (Book 1, 00:18), Emer and Tomas (Book 1, 00:31), Rhian (Book 1, 00:41), Gareth and Cemlyn (Book 2, 01:01). The fax is exactly 47 words:\n")
    L.append(f"> {B.FAX}\n")

    L.append("## Places and travel\n")
    L.append(md_table([(k, v) for k, v in B.SITES.items()], ["Code", "Place"]) + "\n")
    L.append(md_table([(f"{a} to {b}", f"{m} min") for (a, b), m in B.TRAVEL.items()] + [(f"{a} to {b} (blue lights)", f"{m} min") for (a, b), m in B.BLUE_LIGHT.items()], ["Journey", "Night drive"]) + "\n")

    for book, chapters in zip(B.BOOKS, B.ALL_BOOKS):
        words = sum(ch["words"] or 900 for ch in chapters)
        L.append(f"## Book {book['n']}: {book['title']} [{chapters[0]['t']} to {chapters[-1]['t']}]\n")
        L.append(f"**Setting.** {book['setting']}. **Element.** {book['element']}. **Theme.** {book['theme']} **SABLE's mode.** {book['sable_mode']}. **Length.** about {words:,} words over 60 chapters. Alternative title: *{book['alt_title']}*.\n")
        for name, a, b in book["acts"]:
            L.append(f"### Act: {name} [{a} to {b}]\n")
            for i, ch in enumerate(chapters, 1):
                if not (check.minutes(a) <= check.minutes(ch["t"]) <= check.minutes(b)):
                    continue
                who = " + ".join(f"{B.CAST[p]['name'].split()[-1] if p not in ('NADIA','EMER','PRIYA','KEMI','GARETH','MARCUS') else B.CAST[p]['name'].split()[0]} ({l.split('.')[-1].replace('_', ' ').lower()})" for p, l in zip(ch["pov"], ch["loc"]))
                L.append(f"**Ch {i} [{ch['t']}] {TURN[ch['turn']]}.** *{who}.* {ch['beat']} *Sense: {ch['sense']}.*\n")
    L.append("## Who knows what, and when\n")
    L.append(md_table(sorted(((B.FACTS[f], B.CAST[w]["name"], t) for f, w, t in B.LEARNS if w != "ELEANOR"), key=lambda r: check.minutes(r[2])), ["Fact", "Learned by", "At"]) + "\n")

    L.append("## Drafting rules\n")
    for c in CRAFT:
        L.append(f"- {c}")
    L.append("")
    L.append("## Facts checked\n")
    for t, u in SOURCES:
        L.append(f"- {t}. [Source]({u})")
    L.append("\n**Deliberate fiction:**\n")
    for t in LIBERTIES:
        L.append(f"- {t}")
    L.append("")
    L.append("## How to keep it contradiction-free\n")
    L.append("1. Change the story only in `series/scram_sequence/bible.py`.\n2. Run `python3 series/scram_sequence/check.py`. It must end with \"All checks passed\".\n3. Run `python3 series/scram_sequence/render.py > series/scram_sequence/PLAN.md` to refresh this plan.\n4. Draft each book chapter by chapter from its minute. When drafting with BookGeneratorAI, run with `--chapters 60 --target-words 57000 --author \"Jeremy Cryan\"`.\n")
    return "\n".join(L)


if __name__ == "__main__":
    print(render())
