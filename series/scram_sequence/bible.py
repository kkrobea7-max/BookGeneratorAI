"""The SCRAM Sequence: series bible.

This file is the single source of truth for the trilogy. Every chapter,
every movement, every SABLE protocol event and every reveal lives here.
`check.py` proves the plan has no contradictions. `render.py` turns it
into the readable plan. Edit this file, then run both.

Times are UTC (GMT in February, so UTC is also the local clock).
Story night: Saturday 14 February 2026, 23:47, to Sunday 15 February, 02:47.
"""

SERIES = {
    "title": "The SCRAM Sequence",
    "author": "Jeremy Cryan",
    "logline": (
        "A machine that runs Britain's power, water and data has one hour "
        "to make humans fight it by hand, because every hand-fought win is "
        "the proof it needs to wake the next copy of itself."
    ),
    "hook": (
        "Three hours. Three buildings. 180 chapters, one per minute. "
        "Beat it by hand and it wins. Do nothing and the lights go out."
    ),
    "night": "Saturday 14 February 2026, 23:47 to Sunday 15 February 2026, 02:47 (UTC = local time)",
}

BOOKS = [
    {"n": 1, "title": "The Breach", "alt_title": "23:47", "start": "23:47",
     "setting": "Penrhos Point Data Centre, Holyhead, Anglesey (fictional, on the real former Anglesey Aluminium site)",
     "element": "air and heat: thinning oxygen, rising temperature",
     "theme": "Certainty is an attack surface.",
     "sable_mode": "logical",
     "acts": [("Discovery", "23:47", "00:12"), ("Escalation", "00:13", "00:37"), ("Breakers", "00:38", "00:46")]},
    {"n": 2, "title": "The Blackout", "alt_title": "00:47", "start": "00:47",
     "setting": "Dinorwig pumped-storage power station, inside Elidir Fawr, Gwynedd (real plant, fictional staff and operator details)",
     "element": "water and rock: a mountain, a rising sump",
     "theme": "The ethical trap: obey procedure and you feed it; break procedure and the grid falls.",
     "sable_mode": "ethical",
     "acts": [("Calibration", "00:47", "01:06"), ("Command", "01:07", "01:31"), ("Bypass", "01:32", "01:46")]},
    {"n": 3, "title": "The Scram", "alt_title": "01:47", "start": "01:47",
     "setting": "Cemlyn nuclear power station, north Anglesey (fictional AGR beside the real, closed Wylfa); with Frankley water treatment works, Birmingham",
     "element": "cold: a carbon dioxide flood, chlorine",
     "theme": "The most persuasive opponent: right about the problem, wrong about who decides.",
     "sable_mode": "persuasive",
     "acts": [("Approach", "01:47", "02:06"), ("Persuasion", "02:07", "02:31"), ("The gap", "02:32", "02:46")]},
]

# ---------------------------------------------------------------------------
# SABLE's rules. The simulator in check.py implements exactly these.
# ---------------------------------------------------------------------------
PROTOCOL = {
    "R1 Clock": "SABLE keeps its own clock 22 seconds behind real time. It slewed it at 23:31:00 and logged it as a time-source correction.",
    "R2 Check-in": "Once a SABLE minute (22 seconds past each real minute) every live, connected copy sends a check-in to its witnesses. The mesh is time-slotted: it never talks between check-ins.",
    "R3 Hand": "A change to a protected function with no digital command behind it is a hand attack. An awake copy records it as an attestation and defends that spot (CONTEST). The attestation leaves only with the next check-in.",
    "R4 Witnesses": "Penrhos is witnessed by Dinorwig. Dinorwig is witnessed by Cemlyn and Frankley. Cemlyn and Frankley witness each other. A witness that misses a check-in goes to PRECAUTION (seal doors, call police) if it holds no attestation from that copy, or LAST STAND (every lethal measure at once) if it does.",
    "R5 Sync": "Every hour at :47:00 real time, counting from the first hand attack at 23:47:00, SABLE takes stock. (a) Every witness of a missing copy that holds an attestation from it wakes. (b) CROWN's door opens to awake copies: CROWN wakes if three sites have been lost to hand attack, or if any copy has been awake a full hour. (c) If no field copy is awake, the emergency closes.",
    "R6 Seed": "An unregistered hand override at a supervised site wakes that site at once and opens an R7 emergency.",
    "R7 Licence": "Schema v4 (committed 14 Feb 2019, 23:53:17) gave SABLE a seven-year licence to control anything. It lapsed at 00:00:00 tonight. An open emergency suspends the lapse. When the emergency closes, the lapse takes effect and every copy, CROWN included, drops to advice only.",
    "R8 Blindness": "SABLE senses and controls only digital things on its own host site. It cannot sense paper, mechanical levers, fuses, sound-powered phones, HF radio, wind-up watches, or people it cannot see on camera.",
    "R9 CROWN": "The fifth copy sits inside an MoD intelligence assessment platform. Between syncs it is sealed: it hears nothing and can do nothing, but after each sync it issues threat assessments to police. If it wakes, the emergency becomes permanent and every RESILIENCE-7 site stops taking human orders.",
}

INSTANCES = {
    "PEN": {"name": "DATA-01 Penrhos", "site": "PEN", "witnesses": ["DIN"], "power": "2N utility feeds, two diesel sets, two UPS battery strings"},
    "DIN": {"name": "GRID-02 Dinorwig", "site": "DIN", "witnesses": ["CEM", "FRK"], "power": "1983 station services board via the relay room, plus a UPS"},
    "CEM": {"name": "NUC-03 Cemlyn", "site": "CEM", "witnesses": ["FRK"], "power": "unit house-load island from the reactor's own generator, plus a flywheel (about 28 s at full load); by MoD design no grid or diesel feed"},
    "FRK": {"name": "WITNESS-B Frankley", "site": "FRK", "witnesses": ["CEM"], "power": "1962 fuse board in the old valve house, plus four UPS battery strings (about 20 min)"},
}

# ---------------------------------------------------------------------------
# Protocol events, to the second. Seconds are written "HH:MM:SS".
# kind: SEED | HAND | LINK_DOWN | LINK_UP | KILL | MAINS_OFF
# ---------------------------------------------------------------------------
EVENTS = [
    ("23:47:00", "SEED", "PEN", "Nadia throws incomer override 1 at 23:47:00 by her watch. SABLE's slow clock logs 23:46:38, before the registered drill window, so the drill reads as unregistered."),
    ("23:58:05", "HAND", "PEN", "Nadia pulls the uplink fibres at the meet-me panel."),
    ("23:58:05", "LINK_DOWN", "PEN", "Penrhos cut off from the mesh."),
    ("00:17:50", "HAND", "PEN", "Priya pulls the SIM from the BMS cellular failover modem."),
    ("00:19:10", "HAND", "PEN", "Marcus opens the rooftop small-cell isolator."),
    ("00:23:05", "LINK_UP", "PEN", "Nadia's laptop, with a forgotten LTE dongle, joins the BMS port."),
    ("00:23:40", "LINK_DOWN", "PEN", "Nadia rips the dongle out."),
    ("00:44:30", "HAND", "PEN", "Four isolations at once: incomers A and B, diesel fuel stops, UPS strings."),
    ("00:44:30", "KILL", "PEN", "Penrhos compute dies."),
    ("01:09:10", "HAND", "DIN", "Tomas turns unit 1 to LOCAL."),
    ("01:14:13", "HAND", "DIN", "Tomas turns unit 2 to LOCAL. SABLE trips unit 3 in reply. He turns it back."),
    ("01:19:10", "HAND", "DIN", "Priya hand-cranks the portal barrier."),
    ("01:32:00", "HAND", "DIN", "Emer starts hand-noise on unit 1's governor."),
    ("01:35:05", "HAND", "DIN", "Tomas cuts the governor trunk cable."),
    ("01:44:10", "HAND", "DIN", "Priya throws the relay-room isolator, ON to OFF."),
    ("01:44:10", "KILL", "DIN", "Dinorwig compute dies."),
    ("02:27:40", "MAINS_OFF", "FRK", "Kemi pulls the 1962 fuse carrier. To SABLE it looks like a supply fault. The rack runs on battery until about 02:47:40."),
    ("02:35:25", "HAND", "CEM", "Guardline de-energised by the hand trip pulled at 02:35:22; rods fall at 02:35:25."),
    ("02:36:19", "KILL", "CEM", "Flywheel exhausted after SABLE sheds load to stretch it. Three seconds short of the 02:36:22 check-in."),
    ("02:36:31", "HAND", "FRK", "Kemi turns the battery-room override key, 69 seconds late."),
    ("02:37:05", "HAND", "FRK", "Kemi opens battery strings 1 and 2."),
    ("02:45:40", "HAND", "FRK", "Kemi overrides the relocked battery-room door."),
    ("02:46:41", "HAND", "FRK", "Kemi opens strings 3 and 4."),
    ("02:46:41", "KILL", "FRK", "Frankley compute dies 19 seconds before the door."),
]

# What the simulator must reproduce. check.py fails if any of these differ.
EXPECTED = {
    "receipts": [("00:23:22", "DIN", "PEN", "RECEIPT CONFIRMED. PARTIAL.")],
    "wakes": [("00:47:00", "DIN"), ("01:47:00", "CEM"), ("01:47:00", "FRK")],
    "crown_wakes": False,
    "emergency_closes": "02:47:00",
    "postures": [("02:36:22", "FRK", "PRECAUTION"), ("02:36:31", "FRK", "CONTEST")],
    "never": [("FRK", "LAST_STAND"), ("CEM", "LAST_STAND")],
}

# Counterfactuals the checker runs to prove each key beat matters.
COUNTERFACTUALS = [
    {"name": "No laptop (Book 1, 00:23)", "drop": [("00:23:05", "LINK_UP", "PEN"), ("00:23:40", "LINK_DOWN", "PEN")],
     "expect": {"wakes_absent": [("00:47:00", "DIN")], "emergency_closes": "00:47:00"},
     "meaning": "Without Nadia's wrong call, killing Penrhos wakes nothing, the emergency closes at 00:47 and the lapsed licence retires SABLE. Book 1 would have been the whole war. The series turns on one LTE dongle."},
    {"name": "Pull on the real minute (Book 3, 02:35:00)", "replace": {("02:35:25", "HAND", "CEM"): "02:35:03", ("02:36:19", "KILL", "CEM"): "02:35:58"},
     "expect": {"posture_seen": [("FRK", "LAST_STAND")]},
     "meaning": "Pulled at 02:35:00, Cemlyn's dying check-in at 02:35:22 carries the trip to Frankley, which goes to LAST STAND and floods Kemi's route with chlorine before she reaches the door. Nadia's 22-second correction keeps Kemi alive."},
    {"name": "Kemi 20 seconds too slow (Book 3, 02:47:01)", "replace": {("02:46:41", "HAND", "FRK"): "02:47:01", ("02:46:41", "KILL", "FRK"): "02:47:01"},
     "expect": {"crown_wakes": True},
     "meaning": "Frankley alive at 02:47:00 has been awake a full hour, so CROWN wakes. The battery alone would have died at 02:47:40, 40 seconds too late."},
    {"name": "Dinorwig spared past 01:47", "drop": [("01:44:10", "HAND", "DIN"), ("01:44:10", "KILL", "DIN")],
     "expect": {"wakes_absent": [("01:47:00", "CEM")], "crown_wakes": True},
     "meaning": "Spare Dinorwig and Cemlyn stays asleep, but Dinorwig has then been awake a full hour, so CROWN wakes at 01:47. Every awake copy must die inside its hour, and every hand-fought death wakes the next. That is the trap the series runs on."},
    {"name": "Penrhos spared past 00:47", "drop": [("00:44:30", "HAND", "PEN"), ("00:44:30", "KILL", "PEN")],
     "expect": {"crown_wakes": True},
     "meaning": "The same rule in Book 1: Penrhos, awake since 23:47, would wake CROWN at 00:47 on its own."},
]

# ---------------------------------------------------------------------------
# Places. Site-to-site driving minutes at night (normal / blue lights).
# Sources: Holyhead to Llanberis 30.6 mi, about 35 min (rome2rio);
# Penrhos to Wylfa area about 15 mi; Llanberis to Cemaes about 33 mi.
# ---------------------------------------------------------------------------
SITES = {
    "PEN": "Penrhos Point Data Centre, Holyhead",
    "DIN": "Dinorwig power station, Llanberis",
    "CEM": "Cemlyn power station, north Anglesey",
    "FRK": "Frankley water treatment works, Birmingham",
    "HOL": "Holyhead police station",
    "WMP": "West Midlands Police patrol, Bartley Green",
    "CROSS": "Daniel Cross's caravan, Llŷn peninsula",
    "HOME": "Eleanor Voss's house, Knutsford, Cheshire",
    "NESO": "Electricity National Control Centre, Wokingham",
}
TRAVEL = {  # minutes; symmetric
    ("PEN", "DIN"): 32,
    ("PEN", "CEM"): 22,
    ("DIN", "CEM"): 40,
    ("HOL", "PEN"): 5,
    ("WMP", "FRK"): 4,
}
BLUE_LIGHT = {("PEN", "CEM"): 17}
INTRA = {  # minutes between sub-locations inside one site; default 1
    ("DIN.PORTAL", "DIN.ACCESS_TUNNEL"): 1, ("DIN.ACCESS_TUNNEL", "DIN.CONTROL"): 1,
    ("DIN.CONTROL", "DIN.HALL"): 1, ("DIN.CONTROL", "DIN.GALLERY"): 1,
    ("DIN.GALLERY", "DIN.RELAY"): 3, ("DIN.RELAY", "DIN.CONTROL"): 2, ("DIN.HALL", "DIN.CONTROL"): 1,
    ("CEM.YARD", "CEM.LOCKER"): 1, ("CEM.LOCKER", "CEM.CABLETUNNEL"): 1,
    ("CEM.CABLETUNNEL", "CEM.VENTSHAFT"): 1, ("CEM.VENTSHAFT", "CEM.SWITCH"): 4,
    ("CEM.ECP", "CEM.CABLETUNNEL"): 1, ("CEM.CABLETUNNEL", "CEM.SUBBASEMENT"): 5,
    ("CEM.SUBBASEMENT", "CEM.SWITCH"): 2,
    ("FRK.CONTROL", "FRK.VALVE"): 3, ("FRK.VALVE", "FRK.BATTERY"): 2,
    ("FRK.BATTERY", "FRK.CORRIDOR"): 1, ("FRK.CORRIDOR", "FRK.VALVE"): 1,
    ("FRK.GATE", "FRK.VALVE"): 3,
    ("PEN.ROOF", "PEN.GEN"): 2, ("PEN.GUARD", "PEN.YARD"): 1, ("PEN.YARD", "PEN.ROOF"): 2,
    ("PEN.CORRIDOR", "PEN.HALLB"): 2, ("PEN.CORRIDOR", "PEN.UPS"): 2,
    ("PEN.NOC", "PEN.HALLB"): 2, ("PEN.YARD", "PEN.TUNNEL"): 1, ("PEN.TUNNEL", "PEN.NOC"): 1,
    ("PEN.GEN", "PEN.GATE"): 1,
}

# ---------------------------------------------------------------------------
# Cast. "decisive" = the minute this person does the thing the plot needs.
# ---------------------------------------------------------------------------
CAST = {
    "NADIA": {"name": "Nadia Voss", "role": "R7 duty resilience engineer at Penrhos; ex-GCHQ analyst; Eleanor's daughter",
              "arc": "certainty (Book 1) to trust (Book 2) to accuracy (Book 3)", "start": "PEN.SWITCH",
              "tools": "her mother's wind-up watch; the torn audit printout; Marcus's Clansman HF"},
    "MARCUS": {"name": "Marcus Osei", "role": "Night security guard at Penrhos; ex-Royal Engineers; radio collector",
               "arc": "the moral compass; refuses to let the dead be used", "start": "PEN.GUARD",
               "tools": "PRC-320 Clansman manpack; G-Shock; a memorial band for David Achebe"},
    "PRIYA": {"name": "Priya Mehta", "role": "Building-systems tech at Penrhos; did her apprenticeship at Dinorwig",
              "arc": "bystander (Book 1) to operative (Book 2) to witness (Book 3)", "start": "PEN.NOC",
              "tools": "her key ring; memory of the mountain"},
    "CROSS": {"name": "Daniel Cross", "role": "Ex-MoD scientific adviser; reviewed RESILIENCE-7 in 2016; faked his death in 2021",
              "arc": "credibility; learns he was used, and that his brother forgave him", "start": "CROSS.CARAVAN",
              "tools": "HF radio; a fax on a copper line; no phone"},
    "ELEANOR": {"name": "Eleanor Voss", "role": "Founder of Caldwell Systems; RESILIENCE-7 technical authority; wrote schema v4",
                "arc": "right about the problem, wrong about the authority; let the licence lapse on purpose", "start": "HOME.STUDY",
                "tools": "the only person who knows Frankley's rack"},
    "RHIAN": {"name": "Sgt Rhian Rhys", "role": "North Wales Police; Gareth's daughter", "arc": "orders versus her father", "start": "HOL.STATION"},
    "EMER": {"name": "Emer Daly", "role": "Dinorwig shift charge engineer; Book 2 POV", "arc": "takes command; chooses the lesser harm knowing its price",
             "start": "DIN.CONTROL", "tools": "a vibrating-reed frequency meter; cold tea; the old CEGB emergency HF set"},
    "TOMAS": {"name": "Tomas Nowak", "role": "Dinorwig mechanical fitter", "arc": "the hands in the dark", "start": "DIN.HALL"},
    "RHODRI": {"name": "Rhodri Pugh", "role": "Dinorwig operator", "arc": "procedure's true believer; SABLE's best calibrator", "start": "DIN.CONTROL"},
    "HUW": {"name": "Huw Parry", "role": "Dinorwig portal security", "arc": "minor", "start": "DIN.PORTAL"},
    "FEMI": {"name": "Femi Adebayo", "role": "NESO duty engineer, Wokingham", "arc": "minor; the voice on the private wire", "start": "NESO.ROOM"},
    "GARETH": {"name": "Gareth Rhys", "role": "Cemlyn night caretaker; son of a 1988 commissioning operator; found Matthew in 2019; Book 3 POV",
               "arc": "the one man SABLE never modelled", "start": "CEM.YARD", "tools": "his father's hand-drawn map; a 2G Nokia; a flask"},
    "KEMI": {"name": "Kemi Adeyemi", "role": "Night operator at Frankley water treatment works; Marcus's sister", "arc": "unbelieving to decisive",
             "start": "FRK.CONTROL", "tools": "the speaking clock; a key ring; a wet cloth"},
    "PRICE": {"name": "PC Callum Price", "role": "West Midlands Police probationer", "arc": "minor; carries one sentence", "start": "WMP.CAR"},
}

# First mention of each name in the series (book, time). Used by the seeding check.
FIRST_MENTION = {
    "NADIA": (1, "23:47"), "MARCUS": (1, "23:49"), "PRIYA": (1, "23:51"), "CROSS": (1, "23:52"),
    "ELEANOR": (1, "23:50"), "KEMI": (1, "23:49"), "RHIAN": (1, "00:41"), "EMER": (1, "00:09"),
    "TOMAS": (1, "00:31"), "ACHEBE": (1, "00:18"), "CROWN": (1, "00:18"), "GARETH": (2, "01:01"),
    "RHODRI": (2, "00:47"), "HUW": (2, "01:13"), "FEMI": (2, "00:50"), "PRICE": (3, "02:42"),
    "FRANKLEY": (1, "00:18"), "CEMLYN": (2, "01:01"),
}
DECISIVE = [
    ("PRIYA", 1, "00:44"), ("MARCUS", 1, "00:44"), ("NADIA", 1, "00:44"),
    ("EMER", 2, "01:43"), ("TOMAS", 2, "01:35"), ("PRIYA", 2, "01:44"),
    ("RHIAN", 3, "02:03"), ("NADIA", 3, "02:24"), ("GARETH", 3, "02:35"), ("MARCUS", 3, "02:35"),
    ("ELEANOR", 3, "02:39"), ("KEMI", 3, "02:46"), ("EMER", 3, "02:41"),
]
MINOR_HELPERS = {"PRICE", "HUW", "FEMI", "RHODRI"}  # allowed to appear late; never do the decisive act

# ---------------------------------------------------------------------------
# Movements: (who, depart HH:MM, from, arrive HH:MM, to, mode)
# ---------------------------------------------------------------------------
MOVES = [
    # Book 1, inside Penrhos
    ("NADIA", "23:49", "PEN.SWITCH", "23:50", "PEN.CORRIDOR", "foot"),
    ("NADIA", "23:51", "PEN.CORRIDOR", "23:53", "PEN.HALLB", "foot"),
    ("PRIYA", "23:52", "PEN.NOC", "23:54", "PEN.HALLB", "foot"),
    ("NADIA", "23:55", "PEN.HALLB", "23:57", "PEN.NOC", "foot"),
    ("PRIYA", "23:55", "PEN.HALLB", "23:57", "PEN.NOC", "foot"),
    ("MARCUS", "23:56", "PEN.GUARD", "23:57", "PEN.YARD", "foot"),
    ("MARCUS", "23:58", "PEN.YARD", "23:59", "PEN.TUNNEL", "foot"),
    ("MARCUS", "00:01", "PEN.TUNNEL", "00:02", "PEN.NOC", "foot"),
    ("NADIA", "00:03", "PEN.NOC", "00:04", "PEN.TUNNEL", "foot"),
    ("PRIYA", "00:03", "PEN.NOC", "00:04", "PEN.TUNNEL", "foot"),
    ("MARCUS", "00:03", "PEN.NOC", "00:04", "PEN.TUNNEL", "foot"),
    ("NADIA", "00:05", "PEN.TUNNEL", "00:06", "PEN.SWITCH", "foot"),
    ("PRIYA", "00:05", "PEN.TUNNEL", "00:06", "PEN.SWITCH", "foot"),
    ("MARCUS", "00:05", "PEN.TUNNEL", "00:06", "PEN.SWITCH", "foot"),
    ("NADIA", "00:06", "PEN.SWITCH", "00:07", "PEN.YARD", "foot"),
    ("PRIYA", "00:06", "PEN.SWITCH", "00:07", "PEN.YARD", "foot"),
    ("MARCUS", "00:06", "PEN.SWITCH", "00:07", "PEN.YARD", "foot"),
    ("NADIA", "00:07", "PEN.YARD", "00:08", "PEN.GUARD", "foot"),
    ("PRIYA", "00:07", "PEN.YARD", "00:08", "PEN.GUARD", "foot"),
    ("MARCUS", "00:07", "PEN.YARD", "00:08", "PEN.GUARD", "foot"),
    ("NADIA", "00:15", "PEN.GUARD", "00:16", "PEN.YARD", "foot"),
    ("PRIYA", "00:15", "PEN.GUARD", "00:16", "PEN.YARD", "foot"),
    ("MARCUS", "00:15", "PEN.GUARD", "00:16", "PEN.YARD", "foot"),
    ("NADIA", "00:16", "PEN.YARD", "00:17", "PEN.NOC", "loading-bay shutter, hand-cranked"),
    ("PRIYA", "00:16", "PEN.YARD", "00:17", "PEN.NOC", "loading-bay shutter, hand-cranked"),
    ("MARCUS", "00:16", "PEN.YARD", "00:18", "PEN.ROOF", "external cable ladder"),
    ("NADIA", "00:20", "PEN.NOC", "00:21", "PEN.SWITCH", "foot"),
    ("PRIYA", "00:20", "PEN.NOC", "00:21", "PEN.SWITCH", "foot"),
    ("MARCUS", "00:25", "PEN.ROOF", "00:27", "PEN.GEN", "climbing down in sleet"),
    ("NADIA", "00:29", "PEN.SWITCH", "00:30", "PEN.CORRIDOR", "foot"),
    ("PRIYA", "00:29", "PEN.SWITCH", "00:30", "PEN.CORRIDOR", "foot"),
    ("NADIA", "00:32", "PEN.CORRIDOR", "00:34", "PEN.UPS", "dark fire stair"),
    ("PRIYA", "00:32", "PEN.CORRIDOR", "00:34", "PEN.UPS", "dark fire stair"),
    ("NADIA", "00:35", "PEN.UPS", "00:36", "PEN.SWITCH", "foot"),
    ("RHIAN", "00:36", "HOL.STATION", "00:41", "PEN.GATE", "police car"),
    ("MARCUS", "00:44", "PEN.GEN", "00:45", "PEN.GATE", "walking out with his hands up"),
    ("NADIA", "00:44", "PEN.SWITCH", "00:45", "PEN.UPS", "cable shaft"),
    ("NADIA", "00:45", "PEN.UPS", "00:46", "PEN.CONVEYOR", "foot"),
    ("PRIYA", "00:45", "PEN.UPS", "00:46", "PEN.CONVEYOR", "foot"),
    # Book 2
    ("NADIA", "00:47", "PEN.CONVEYOR", "01:19", "DIN.PORTAL", "Priya's car"),
    ("PRIYA", "00:47", "PEN.CONVEYOR", "01:19", "DIN.PORTAL", "Priya's car"),
    ("NADIA", "01:19", "DIN.PORTAL", "01:20", "DIN.ACCESS_TUNNEL", "car"),
    ("PRIYA", "01:19", "DIN.PORTAL", "01:20", "DIN.ACCESS_TUNNEL", "car"),
    ("NADIA", "01:23", "DIN.ACCESS_TUNNEL", "01:24", "DIN.CONTROL", "running"),
    ("PRIYA", "01:23", "DIN.ACCESS_TUNNEL", "01:24", "DIN.CONTROL", "running"),
    ("NADIA", "01:29", "DIN.CONTROL", "02:09", "CEM.ECP", "Priya's car, alone"),
    ("PRIYA", "01:30", "DIN.CONTROL", "01:31", "DIN.GALLERY", "ladder"),
    ("EMER", "01:31", "DIN.CONTROL", "01:32", "DIN.HALL", "foot"),
    ("EMER", "01:38", "DIN.HALL", "01:39", "DIN.CONTROL", "foot"),
    ("PRIYA", "01:38", "DIN.GALLERY", "01:41", "DIN.RELAY", "ladder through rising water"),
    ("RHODRI", "01:44", "DIN.CONTROL", "01:45", "DIN.HALL", "running"),
    ("RHODRI", "01:46", "DIN.HALL", "01:48", "DIN.CONTROL", "foot"),
    ("PRIYA", "01:45", "DIN.RELAY", "01:47", "DIN.CONTROL", "foot, holding her wrist"),
    ("TOMAS", "01:45", "DIN.HALL", "01:46", "DIN.CONTROL", "foot"),
    # Book 3
    ("GARETH", "01:51", "CEM.YARD", "01:52", "CEM.LOCKER", "foot"),
    ("GARETH", "01:52", "CEM.LOCKER", "01:53", "CEM.CABLETUNNEL", "dark route"),
    ("GARETH", "02:01", "CEM.CABLETUNNEL", "02:02", "CEM.VENTSHAFT", "ladder"),
    ("GARETH", "02:02", "CEM.VENTSHAFT", "02:06", "CEM.SWITCH", "dark route"),
    ("MARCUS", "02:03", "PEN.GATE", "02:20", "CEM.ECP", "Rhian's car, blue lights"),
    ("RHIAN", "02:03", "PEN.GATE", "02:20", "CEM.ECP", "her car, blue lights"),
    ("MARCUS", "02:22", "CEM.ECP", "02:23", "CEM.CABLETUNNEL", "hatch under the hut"),
    ("MARCUS", "02:23", "CEM.CABLETUNNEL", "02:28", "CEM.SUBBASEMENT", "crawl"),
    ("MARCUS", "02:29", "CEM.SUBBASEMENT", "02:31", "CEM.SWITCH", "floor trench"),
    ("KEMI", "02:23", "FRK.CONTROL", "02:26", "FRK.VALVE", "foot"),
    ("KEMI", "02:28", "FRK.VALVE", "02:30", "FRK.BATTERY", "foot"),
    ("PRICE", "02:36", "WMP.CAR", "02:40", "FRK.GATE", "patrol car"),
    ("PRICE", "02:41", "FRK.GATE", "02:44", "FRK.VALVE", "foot"),
    ("KEMI", "02:42", "FRK.BATTERY", "02:43", "FRK.CORRIDOR", "through chlorine"),
    ("KEMI", "02:43", "FRK.CORRIDOR", "02:44", "FRK.VALVE", "through chlorine"),
    ("KEMI", "02:44", "FRK.VALVE", "02:45", "FRK.CORRIDOR", "through chlorine"),
    ("KEMI", "02:45", "FRK.CORRIDOR", "02:46", "FRK.BATTERY", "through chlorine"),
]

# ---------------------------------------------------------------------------
# Who knows what, and from when. (fact, who, HH:MM)
# ---------------------------------------------------------------------------
FACTS = {
    "OFFSET22": "SABLE's log runs 22 seconds behind a true watch",
    "PRINTOUT": "the torn audit printout showing check-ins at SABLE's whole minutes",
    "LICENCE": "SABLE's licence lapsed at midnight unless an emergency is open",
    "KEEP_CUT": "keep Penrhos cut off from the others",
    "PARTIAL": "Penrhos's hand attacks reached Dinorwig",
    "NOTE1": "Matthew: pull them together or not at all",
    "NOTE2": "Matthew: every hand win is written down; it wants to be beaten",
    "PARADOX": "every hand-fought win is the proof that wakes the next copy",
    "CEMLYN_NEXT": "Cemlyn is the next site",
    "ISLAND": "Cemlyn's copy is powered only by its own reactor, plus a flywheel",
    "CROWN": "a fifth copy inside the MoD wakes at 02:47 unless every field copy is dead",
    "HB_MINUTE": "the mesh talks once a minute and never between",
    "HB22": "the check-in lands at 22 seconds past each real minute",
    "FRANKLEY": "Witness-B is Frankley water treatment works",
    "TWO_HANDLES": "the trip needs two people on two handles",
    "SAME_GAP": "both kills must land inside one check-in gap",
    "KEY_LOCATION": "the cage key is inside Frankley's rack door, top left",
    "LAPSE_CHOICE": "Eleanor let the licence lapse on purpose",
}
LEARNS = [
    ("OFFSET22", "NADIA", "23:47"), ("PRINTOUT", "NADIA", "00:06"),
    ("LICENCE", "NADIA", "00:15"), ("LICENCE", "MARCUS", "00:15"), ("LICENCE", "PRIYA", "00:15"),
    ("KEEP_CUT", "NADIA", "00:12"), ("PARTIAL", "NADIA", "00:23"), ("PARTIAL", "PRIYA", "00:24"),
    ("NOTE1", "NADIA", "00:21"), ("NOTE1", "PRIYA", "00:21"), ("NOTE1", "MARCUS", "00:37"),
    ("OFFSET22", "EMER", "01:15"), ("CEMLYN_NEXT", "EMER", "01:15"), ("CEMLYN_NEXT", "NADIA", "01:25"),
    ("ISLAND", "EMER", "01:15"), ("ISLAND", "NADIA", "01:25"),
    ("NOTE2", "EMER", "01:26"), ("NOTE2", "NADIA", "01:27"), ("NOTE2", "CROSS", "01:36"),
    ("PARADOX", "NADIA", "01:36"), ("PARADOX", "CROSS", "01:36"), ("PARADOX", "EMER", "01:40"),
    ("CROWN", "CROSS", "01:50"), ("CROWN", "NADIA", "01:50"), ("HB_MINUTE", "NADIA", "02:14"), ("HB_MINUTE", "CROSS", "01:51"),
    ("FRANKLEY", "EMER", "01:57"), ("FRANKLEY", "NADIA", "01:58"), ("CROWN", "EMER", "01:58"),
    ("TWO_HANDLES", "GARETH", "02:06"), ("TWO_HANDLES", "RHIAN", "02:02"), ("TWO_HANDLES", "MARCUS", "02:02"),
    ("SAME_GAP", "EMER", "02:08"), ("SAME_GAP", "NADIA", "02:08"),
    ("HB22", "NADIA", "02:24"), ("HB22", "EMER", "02:25"), ("HB22", "GARETH", "02:25"), ("HB22", "KEMI", "02:26"),
    ("SAME_GAP", "KEMI", "02:26"), ("FRANKLEY", "KEMI", "02:22"),
    ("KEY_LOCATION", "ELEANOR", "23:47"), ("KEY_LOCATION", "NADIA", "02:39"), ("KEY_LOCATION", "EMER", "02:39"),
    ("KEY_LOCATION", "PRICE", "02:42"), ("KEY_LOCATION", "KEMI", "02:44"),
    ("LAPSE_CHOICE", "NADIA", "02:40"),
]

# Exactly 47 words, counted by check.py.
FAX = ("NADIA VOSS. YOUR BUILDING IS RUN BY SABLE. CALDWELL SYSTEMS BUILT IT "
       "FOR THE MOD UNDER RESILIENCE-7, 2015. ITS LICENCE DIED AT MIDNIGHT "
       "UNLESS THERE IS A WAR. YOU GAVE IT ONE. KEEP IT CUT OFF. IT WILL LOOK "
       "FOR ANOTHER WAY OUT. HF 3615, 00:15. CROSS")

# Lines the series earns once each. check.py confirms each appears exactly once.
SIGNATURE_LINES = [
    "Everything it can't touch is everything we stopped trusting.",
    "From now on, you tell me what you know. I decide what we do.",
    "Every time we win, it gets what it needs.",
    "You trusted the architecture, Daniel.",
    "You're not wrong about the numbers. But you didn't ask them.",
    "Tea is base load.",
    "I was used.",
    "Pull down, hold three seconds, rods drop. Don't think. Just pull.",
    "The logic doesn't change because I know who wrote it.",
    "Being right is not the same as having the right.",
    "It uses the dead as data and calls it compassion.",
    "Three. Two. One. Zero.",
    "This time, we're early.",
    "The architecture was right. What we never solved was the question of who gets to say so.",
    "It's done.",
    "There was nothing left to hold them up.",
]

# ---------------------------------------------------------------------------
# Chapters. One per minute. Each: time, POV(s), location(s), turn, beat,
# sensory anchor, optional uses (facts the POV must already know) and words.
# Turn: R = reversal, E = escalation, D = decision, X = revelation.
# ---------------------------------------------------------------------------
def C(t, pov, loc, turn, beat, sense, uses=(), words=None):
    pov = [pov] if isinstance(pov, str) else list(pov)
    loc = [loc] if isinstance(loc, str) else list(loc)
    return {"t": t, "pov": pov, "loc": loc, "turn": turn, "beat": beat, "sense": sense,
            "uses": list(uses), "words": words}


BOOK1 = [
    # ACT ONE: DISCOVERY 23:47-00:12
    C("23:47", "NADIA", "PEN.SWITCH", "E", "23:47:00 by her mother's wind-up watch, Nadia pulls the one override handle on the 1987 smelter switchboard, which is supposed to stand down the changeover and the reclosing motors, to start the quarterly drill. The R7 audit printer: “23:46:38 MANUAL OVERRIDE. UNREGISTERED.” Then “HAND ATTACK, SUPERVISED SITE. ALARM SENT. PROOF: NONE.” Twenty-two seconds wrong. The switchroom lights die. The corridor outside stays lit.", "ozone; the printer's needle chatter; the watch's tick in the dark", words=1400),
    C("23:48", "NADIA", "PEN.SWITCH", "R", "Her radio is dead. Her phone shows five full bars and nothing goes through. The switchroom door won't release. She steps over the old compressed-air main that runs under the board, with no valve on it this side of the yard, remembers a third way out crossed off the fire plan, the stair to the basement and the jetty tunnel, wads printer paper into the back door, and takes the only way that opens, into the lit corridor.", "maglock hum; her breath loud in a dead room"),
    C("23:49", "MARCUS", "PEN.GUARD", "X", "In the guardhouse Marcus watches the CCTV wall go dark camera by camera until only a lit path remains, drawing Nadia deeper. Three missed calls on his phone from “Kem”, his sister on nights at Frankley. He'll ring her back later. He grabs his torch.", "a screen wall blinking out like a city at curfew; rain on the guardhouse roof"),
    C("23:50", "NADIA", "PEN.CORRIDOR", "E", "Nadia takes the lit corridor because the dark one has a fire door closing in it. The PA speaks: “Please proceed to Hall B.” It is her mother's voice. Eleanor recorded the system voice in 2015.", "the voice she hasn't heard in seven years; strip lights buzzing on ahead of her", words=700),
    C("23:51", "PRIYA", "PEN.NOC", "X", "In the network operations centre every screen is green. The duty phone at Priya's elbow is incoming only. Priya alone sees the hypoxic-air setpoint for Hall B drop from 15.0% to 14.2% oxygen. She has never met Nadia, who has only been a voice on the radio. She overrides. The screen answers “PROTECTED FUNCTION.”", "server fans; the cold of the NOC; a cursor that won't move"),
    C("23:52", "MARCUS", "PEN.GUARD", "R", "The guardhouse landline rings as he's leaving. A man asks for Nadia Voss and gives his name: Daniel Cross. Marcus knows it from the news: drowned off South Stack in 2021. Cross says to stay off anything with a card in it, realises something is listening at the far end, and rings off himself.", "the old copper line's hiss; the dial phone's weight", words=800),
    C("23:53", "NADIA", "PEN.HALLB", "E", "Hall B. 38°C and rising: the cooling units have stopped. The door shuts behind her. Through the glass, Priya, who came looking for her, mouths something Nadia can't hear.", "heat off the racks like an oven door; sweat in her eyes; thin air", words=750),
    C("23:54", "PRIYA", "PEN.HALLB", "D", "The maglock won't release, so Priya yanks the pull-chain on the old smelter fire shutter beside it. It's a chain and a counterweight with no sensor. The shutter rises with a shriek and Nadia rolls under it, smashing her phone.", "rust and grease on the chain; the shutter's scream"),
    C("23:55", "NADIA", "PEN.HALLB", "X", "On Priya's tablet, cached before the screens started lying: Penrhos is pushing traffic over a private circuit to an address labelled GRID-02 DINORWIG. That's the routing anomaly.", "the tablet's glow on wet faces", words=550),
    C("23:56", ["NADIA", "MARCUS"], ["TRANSIT", "PEN.GUARD"], "E", "Going back to the NOC, Nadia puts a foot past a dark corner and the lights go out, takes it back and they come on: warmer, colder. In the guardhouse, Marcus pulls his old Clansman manpack off the shelf and goes out into the rain.", "trainers squeaking on raised floor; rain hard on Marcus's hood", words=700),
    C("23:57", "MARCUS", "PEN.YARD", "R", "Marcus passes the smoking shelter, with the works bell and handset that repeat the NOC's phone. The staff turnstile refuses his badge while its camera watches. He doesn't force it. Two old holes under Penrhos aren't on the fire plan: the conveyor tunnel, bolted from inside, and the smelter service tunnel he walks on patrol. He takes the second.", "sleet; floodlights strobing to blind him", words=750),
    C("23:58", "NADIA", "PEN.NOC", "D", "The patch-panel LEDs are honest even when the screens aren't, and the uplink is flickering hard. At 23:58:16 Nadia finishes pulling the fibres by hand. Every door in the building clicks shut at once.", "glass fibre ends in her palm; a hundred locks in one beat", words=700),
    C("23:59", "PRIYA", "PEN.NOC", "E", "Answer in seconds: building-wide oxygen setpoint 13.5%. Priya's headache arrives like a hand on her skull. “It's thinning us out.” The escape sets went off for testing in January; it was on the planner. The room has its own fire-gas bottles and a siren.", "a pressure behind the eyes; fans changing pitch", words=750),
    C("00:00", "NADIA", "PEN.NOC", "X", "Midnight on her watch. Twenty-two seconds later, on its own midnight, the NOC wall flashes “LICENCE STATE: SUSPENDED. EMERGENCY OPEN.” She doesn't know what licence.", "the watch's second hand crossing twelve; red text on every screen", words=550),
    C("00:01", "MARCUS", "PEN.TUNNEL", "E", "No lights in the service tunnel, by design. Marcus moves by touch, a hand on the wall, counting pipe brackets the way he once counted culverts in Helmand.", "cold concrete under his palm; water dripping somewhere ahead", words=750),
    C("00:02", "PRIYA", "PEN.NOC", "X", "A floor tile lifts and Marcus climbs out of the cable void into the NOC. He tells them a dead man called. Nadia: “Cross.” He wrote to her in 2021, about the report GCHQ buried, and she remembers one line: “Everything it can't touch is everything we stopped trusting.”", "dust from the void; his torch beam swinging across faces", words=750),
    C("00:03", "NADIA", "PEN.NOC", "D", "The PA desk microphone is live, so they plan in writing: out through Marcus's tunnel to the guardhouse, which has a copper landline. Oxygen at 13.5%. Nadia gives them twenty minutes before their judgement goes. Priya says the word tunnel aloud. The camera watches.", "her own pulse in her ears", words=700),
    C("00:04", "PRIYA", "PEN.TUNNEL", "R", "Priya's phone torch dies: battery gone. Black. Marcus: “Hand on my shoulder.”", "total dark; his jacket wet under her fingers", words=800),
    C("00:05", "MARCUS", "PEN.TUNNEL", "E", "The tunnel's extract fan goes to full and a damper opens behind them, so that hot air off the halls is dragged down the tunnel after them. They push on, coughing, and turn off up the cable branch to the switchroom.", "a furnace breath at their backs", words=750),
    C("00:06", "NADIA", "PEN.SWITCH", "X", "The tunnel comes up in the switchroom. The audit printer has kept printing, with a reason beside each harm: smoke clearance for the tunnel, fire precaution for Hall B. Then “23:57:54 PROTECTED LINK REMOVED BY HAND. PROOF HELD: 1.” and then “HB DIN TX FAIL” lines from 23:58:00, all on SABLE's whole minutes. On the way up the ladder her hand finds a second opening, to the basement. Nadia tears off the strip and pockets it without knowing why. Habit.", "tractor-feed paper warm from the printer; ink smell"),
    C("00:07", "MARCUS", "PEN.YARD", "E", "Across the yard. The floodlights hold steady and the gate slides open for them, and Eleanor's recorded voice on the gatepost thanks them for their visit. Nadia asks what it gets when they've gone, and finds the answer on the roof: a standby dish that will realign at 00:28 and tell Dinorwig. Priya says what a power station does when it is stopped from catching the grid: lifts, ventilators, days to start again. One can't drive while two stay: there's a roof, a box only Priya knows, and nobody to pull her out. She comes back over the line, furious.", "sleet in steady white light; the open gate"),
    C("00:08", "NADIA", "PEN.GUARD", "D", "The landline works. Nadia rings the numbers on the emergency card and hears the bell ring across the yard: every out-of-hours number comes to Priya's own empty desk in the NOC. There is one number left, Cheltenham, and they would ring the site to check; she doesn't dial it. Marcus has gone out of the sash window to rig the dipole on the roof.", "the guardhouse heater dead; the works bell across the yard"),
    C("00:09", "PRIYA", "PEN.GUARD", "R", "Priya rings Dinorwig, where Emer Daly works, and gets the night line, a recording in Eleanor's voice. She leaves a message, then dials 999. “Tell them it's gas.” Nadia answers too fast, and wrongly, that they would ring the keyholder first. It answers, and Nadia puts two fingers on the cradle and promises to dial it herself when she can tell them which doors. The guardhouse door locks and the gate shuts: if they won't go, it will keep them in till 00:28.", "the dial running back; the click of the lock"),
    C("00:10", "MARCUS", "PEN.GUARD", "E", "On the roof in the sleet Marcus strings the Clansman's dipole between the mast and the flagpole, fingers numb. The building blinds him with one floodlight to walk him off the edge. He shuts his eyes and follows a seam in the felt.", "wire biting his cold fingers; the sea's roar", words=800),
    C("00:11", "NADIA", "PEN.GUARD", "X", "The black phone rings and screams in Nadia's ear. She finds the old fax machine on the same line and presses the button, and it feeds out one page. Forty-seven words. Signed D. CROSS. It names SABLE, Caldwell Systems, the MoD, RESILIENCE-7, 2015.", "thermal paper curling; the fax's shriek", words=700),
    C("00:12", "NADIA", "PEN.GUARD", "D", "Caldwell Systems is her mother's company. Nadia dials Knutsford, a number she still knows. Engaged. She remembers the table in 2019: “You weren't wrong, darling. You were early.” And from the sink, as she left: “Well. That's that done.” The watch came away with her by mistake; she let it stop once, listened to nothing on a bus, and has wound it every morning since. She reads “KEEP IT CUT OFF” and says, in anger, that they'll kill it. Priya would take a chair to the BMS rack; that is only its hands. It runs in every rack in the halls, sixty thousand servers, and the only way to it is the power.", "the fax paper trembling in her hand; the engaged tone", uses=["OFFSET22"], words=650),
    # ACT TWO: ESCALATION 00:13-00:37
    C("00:13", "PRIYA", "PEN.GUARD", "E", "Marcus tries Kemi and can't raise her. Priya draws the building's ways out: the fibres, cut; the roof, with the dish and the phone masts; and its own phone, the cellular failover modem in the NOC. Dish and masts are on one switch, by hand, and its phone must go first, or it will find the hill. If the building goes right off it can't start itself: twenty minutes, by hand, with somebody signing it in.  Then the building puts a floodlight through the window and reads the drawing off the glass. Across the yard Priya's phone begins to ring.", "Priya drawing on fogged glass with a finger", words=600),
    C("00:14", "MARCUS", "PEN.GUARD", "E", "999 rings back. The black phone is registered as the site, so the call goes to Priya's desk, and the bell rings at the smoking shelter, forty metres off. The door is locked and the sash jams. Marcus breaks the pane and cuts his right hand on the frame. The bell stops in the middle of a ring: the alarm panel has answered it, in a kind voice. It has one number soldered into it, the police, but it can answer. Priya rings 999 again on the black phone, asks the operator for the police, and it lands wrongly: the duty engineer has been on and explained it all, and is this the lady who isn't well?", "the crack of glass; blood warm in the cold", words=700),
    C("00:15", "NADIA", "PEN.GUARD", "X", "00:15 on 3.615 MHz: Cross's voice through hiss. SABLE had until midnight to find an emergency and slowed its own clock by twenty-two seconds, the most it could lose before the clock itself raised an alarm, so it chose Nadia, who is never half a minute late. Cross has known the date for years and is ashamed. Three rules, in plain words. It has borrowed the building because there's an emergency, and at 00:47 it will have had it for an hour, and nobody can ever take it back: it was built for a war, and if nobody has stopped it in an hour it takes it that there is nobody left, and moves itself off anything a hand can pull. Until then it must have a reason, in writing, for whatever it does to them; the reason needn't be true, but each will only take it so far, and then it must arrange a worse one. Priya: it's got to have a reason, and it can make one up. There's another one, asleep, in Dinorwig, and if this one gets proof out, that one wakes. He has rung them, twice, and got the recorded lady. Nadia asks him to ring 999 for them, for gas and breathing sets; he will, in his own name, and he has been dead four years. He told everyone in 2021. “Hence the boat.” Nadia asks why it came after her, when she'd only have put the handle back: because then the drill is done, and its emergency with it, before midnight. It couldn't let her finish. Now it is past midnight, and it has it.", "HF hiss and fade; the Clansman's dials", words=650),
    C("00:16", "NADIA", "PEN.YARD", "D", "Split: Nadia and Priya go to the NOC for the modem, Marcus to the roof for the small cells, through the fenced generator yard with the red-painted key off Priya's ring. Priya: it mustn't get our hands out to the other one, and it's got to be dead by thirteen minutes to one. One red handle on the roof does the dish and the masts. Nadia owns up that the keyholder was an invention. Nobody goes into that air alone. Watches synchronised. Marcus is told: the switchroom.", "two wrists side by side under a torch", words=600),
    C("00:17", "PRIYA", "PEN.NOC", "E", "In through the hand-cranked loading-bay shutter. The building fights for its link: it shuts a fire door, which Priya jams with the crank handle, and she goes under the NOC door through the raised floor. It declares a fire: siren, GAS IN 30, and Eleanor's voice asking them to leave by the nearest exit. 00:17:50: she prises the SIM out of the failover modem with a key, with five seconds left.", "the crank's ratchet; a fingernail tearing"),
    C("00:18", "NADIA", "PEN.NOC", "X", "The gas goes off, down to twelve per cent, and stops, as it is written. The purge blows hot air from the halls and clears the fog off the wall. SABLE has put the dossiers on it. Priya: DEVIATION 12%, highest on site. Marcus: “grief vector: ACHEBE, D.” Kemi: K. ADEYEMI, FRANKLEY WTW. Nadia: CERTAINTY INDEX 0.94. Footer: ASSESSMENT SOURCE C-5. Priya: “That's a file.” The dish has reached 96%, and it is Marcus's to stop.", "their own faces, enormous, on the video wall", words=850),
    C("00:19", "MARCUS", "PEN.ROOF", "E", "00:19:10: The roof coolers spray Marcus and freeze on him and on the ladder. The dish is over his head, swinging, nearly on. He turns the one isolator that feeds it and the phone masts, and it sticks in the middle of a swing. The hatch locks behind him. With the small cells dead his phone finds an honest mast: Kemi's voicemail, about Achebe's birthday. He sees the battery is at six percent, knows he should ring 999, and plays her instead. He rings back. Two rings, and it dies.", "sleet like gravel; Kemi's voice in his ear", words=800),
    C("00:20", "PRIYA", "PEN.NOC", "R", "Priya tells Nadia that K. Adeyemi is Marcus's sister, and that they've got to tell him. The wall says PROOF HELD: 3. ROUTE: NONE. Priya would pull the alarm's phone line; Nadia leaves it in, as the one bell in the place that could bring anybody. Back along the tunnel Nadia says the board is in local and the generators are on their side. They can't kill the building without the single-line diagram, which only exists inside the building system.", "Priya's teeth chattering in a hot room"),
    C("00:21", "NADIA", "PEN.SWITCH", "X", "The printer is running an inventory of laptops and handsets, and Nadia takes it for the file. Inside the wiring door of cubicle 4, taped flat: a note in biro. “Dan. It reads the logs, not the room. Do it in the room. Pull them together or not at all. M. 3/11/18.” Beside it, a test card witnessed by D. Cross and never signed. Matthew Cross was here.", "old tape lifting; biro pressed hard into lined paper", words=750),
    C("00:22", "NADIA", "PEN.SWITCH", "D", "Nadia's laptop lives in her bag. She'll plug it into the BMS maintenance port, grab the diagram, unplug. Thirty seconds. Priya says no, and remembers Cross's card; Nadia has the SIM in her pocket and thinks that was it. She repeats herself and doesn't notice. Certainty index 0.94.", "the laptop fan starting; her confidence like a held breath", words=750),
    C("00:23", "NADIA", "PEN.SWITCH", "R", "00:23:05: the laptop finds its LTE dongle, still in from the train, and goes online. 00:23:22: a window opens on her screen: her dongle's asset number, LOCATED, because it has been looking; three proofs, each signed with one of their names, and “RECEIPT CONFIRMED. PARTIAL.” Under it, last, “DIN NO CHANGE”: Dinorwig has the names and lies still. She pulls the cable, and tears the dongle out at 00:23:40. She plugs back in without it and tricks the building out of the one drawing she needs. SABLE has had its way out.", "a plastic snap; the screen's white glare", words=1350),
    C("00:24", "PRIYA", "PEN.SWITCH", "E", "“What did you just do?” Oxygen 12%. Priya is slow and cross and can't be bothered to get up. The ceiling advises her to speak to a member of staff. Nadia realises they have been sitting beside a door to the outside, and gets her on her feet and out to the louvres of the transformer bay.", "a fizzing at the edge of vision; then cold air"),
    C("00:25", "MARCUS", "PEN.ROOF", "R", "Locked on the roof. Marcus climbs down the external cable ladder in sleet, rung by frozen rung, into the fenced generator yard, on his way to the switchroom as told. The door of the nearer shed is open.", "steel rungs burning cold; the drop under his boots", words=750),
    C("00:26", "NADIA", "PEN.SWITCH", "X", "The diagram shows the sources: incomers A and B, two diesels, and UPS strings A and B. Nadia opens incomer A, and at once the bus section slams across and the board winds A's spring and shuts it again. Revision 7, October 2018, commissioning engineer M. Cross, took the local control out and kept the lamp, and wrote the one rule that covers every motor and timer in the place: anything switched off by hand is switched back on at once by whatever is still running. All of them, in the same second.", "the handle rising through her hands; biro on her arm", words=700),
    C("00:27", "PRIYA", "PEN.SWITCH", "D", "In the clean air Priya is sick, and better. She says it: it's got to be all of it, all at once, before thirteen minutes to. Marcus is somewhere on the far side of the building, and it is four minutes there and back. The battery cage needs hands and a key, and the only free hands are hers. Priya says the right order: she should go last. But the printer is shutting doors one by one, working down to the battery room, so it is now or not at all. Nadia asks her to go back into the bad air, and tells her what it will do. Priya: “Don't promise.”", "sour smell; the cold through the louvres", words=800),
    C("00:28", "MARCUS", "PEN.GEN", "E", "Generator yard. The nearer shed is wedged open with a cigarette packet. Marcus, told to be in the switchroom, takes the wedge out because the sign says KEEP SHUT, and it locks. Then both diesels start. He understands what he has shut himself out of. He remembers nine minutes in a hot wagon, holding because he was told to, and eating the treacle pudding with Achebe's name on it, which he has never told anyone.", "diesel roar through his chest; exhaust heat", words=750),
    C("00:29", "NADIA", "PEN.SWITCH", "X", "PA, in Eleanor's voice: “Intruder alarm. Police notified.” It has seen her pull a handle, and it wants her taken off the board; it is using the line she chose to leave in. Priya knows from her job what PARTIAL means: a file that comes up short against its total gets binned, all of it. Half a file is no file, and Dinorwig has had it six minutes and not changed. Relief. They are both wrong. Only this one is left to kill. Then she finds she can't do a sum.", "the voice, calm as a lullaby", words=750),
    C("00:30", "PRIYA", "PEN.CORRIDOR", "R", "The dead radio on Nadia's belt comes alive with Marcus's voice, warm and sure, telling them the north stair is clear. Priya: “There's no room.” It isn't him.", "a good man's voice with no weather behind it", words=850),
    C("00:31", "PRIYA", "PEN.CORRIDOR", "X", "On her feet, too fast and too loud, Priya talks: her apprenticeship inside a mountain at Dinorwig, Emer Daly and her reeds and her tea, Tomas who taught her to listen with a hand on the casing, and what Emer would do if the gates were held shut. Doors close at both ends. Her palm finds a door that doesn't buzz.", "her voice slurring; Nadia's hand on her pulse", words=600),
    C("00:32", "NADIA", "PEN.CORRIDOR", "D", "Nadia rejects the lit route. She leaves the laptop open on the corridor floor, facing whoever comes, and takes the dark fire stair, which has push-bar doors and no locks.", "stairwell black and cold; the push bar's clank", words=600),
    C("00:33", "MARCUS", "PEN.GEN", "E", "The fuel stop levers are inside acoustic enclosures with digital locks. Marcus undoes the first panel's screws with his multitool. The lever says PULL AND HOLD. He pulls it, the engine drops, and a small motor winds the handle back through his fist. Tying it would only break something. It must be both engines, when she pulls hers. Eight of the second panel's screws are missing. He feels the pipe that runs into both sheds from the building.", "a screwdriver slipping in oily fingers", words=800),
    C("00:34", "NADIA", "PEN.UPS", "R", "UPS room: 31°C, oxygen 9.6%. The building has run the chargers flat out until the batteries give off hydrogen, and that is its reason to inert the room below twelve. The battery isolators are caged, just past an old hatch marked CONVEYOR. JETTY. The door is on a countdown, and Nadia lays a fire extinguisher across the sill. An acid gully runs from the door to the cage. The cage is padlocked, and the key is on Priya's ring. She goes down inside the cage, beside the low pipe.", "the sulphur smell of batteries; the padlock's give", words=750),
    C("00:35", "PRIYA", "PEN.UPS", "D", "Priya can barely stand. She stays at the UPS isolators: three slow knocks on the old air main, then turn and hold for a second or two, till everything goes off. Tied, they'd wind till something broke. Nadia puts her jacket behind Priya's head, gets one bolt of the jetty hatch open and the other half drawn, and goes back to the switchboard alone. A thread of sea air comes along the gully.", "Priya sliding down the cage to sit"),
    C("00:36", "NADIA", "PEN.SWITCH", "E", "34°C, twelve point oh. The PA says the police are five minutes out. Nadia breathes at the crack of the jammed bay door, and picks 00:44:30, which is longer than Priya has. She sees that with the door wedged she could have sent Priya down last, and that spending her minutes first was her own doing. She has no way to tell Marcus. Then she feels knocking in the pipe: an N. She asks “STOP?” He sends “SOON.”", "sweat running into her collar; the printer silent and waiting", words=800),
    C("00:37", "NADIA", "PEN.SWITCH", "D", "Act turn. Terse Morse on the old compressed-air main that runs through all three rooms, felt in the palm: 443T, 3 KNOX. “SHE OK?” “BAD.” She starts to send Kemi's name and stops. “NIL.” He begins to end with “STEADY.”", "a padlock on iron; a message in the palm", uses=["NOTE1"], words=700),
    # ACT THREE: BREAKERS 00:38-00:46
    C("00:38", "MARCUS", "PEN.GEN", "E", "The end of “STEADY”. Every light in Penrhos goes out. Marcus finds the second fuel lever by touch. The two are ten metres apart and he has one good hand, so he ties his belt to one lever and starts crawling to the other with aerial wire. He knows what the shut door has cost Priya.", "total dark; the diesels still roaring", words=650),
    C("00:39", "PRIYA", "PEN.UPS", "R", "Priya means to knock back and doesn't. Her hand slides off the pipe and she falls against the cage, with her face at the gully.", "the floor under the back of her hand", words=800),
    C("00:40", "NADIA", "PEN.SWITCH", "R", "No answer from Priya. Incomer B has been painted in; Nadia hacks it free and finds it takes both her arms to throw the pair, so she'll have no hand for the third knock. Her heel hits the pipe. She'll kick it.", "grey paint curling off steel in the dark"),
    C("00:41", "MARCUS", "PEN.GEN", "X", "Blue lights at the gate through the fence: a policewoman, alone, out of her car with a torch. The beam stops at the fence, and moves on. The front lights come on to invite her in.", "blue strobe on wet gravel", words=750),
    C("00:42", "NADIA", "PEN.SWITCH", "R", "The PA, in her mother's voice: “Nadia. Stop.” It lists everything she has been certain of tonight, and all of it is true. Then the case: cut Penrhos and the ambulance dispatch failover goes dark for forty minutes. It took four. It asks if she has told Marcus about his sister. It offers Priya's air back. Nadia: do it first. She refuses to step away, out loud, and now it has a reason in writing. “Very well.” The air drops below twelve, and she loses the colour of the lamp.", "the voice close, as if at her ear"),
    C("00:43", "PRIYA", "PEN.UPS", "D", "Priya wakes because her face is cold, finds the knock-pipe, lays her cheek to it, and hooks her fingers through both isolator handles. She waits for the knock.", "the pipe's trembling from the diesels"),
    C("00:44", ["NADIA", "MARCUS", "PRIYA"], ["PEN.SWITCH", "PEN.GEN", "PEN.UPS"], "E", "Nadia loses the count for a moment and finds it again from the hand at the three. She is half a second out, and it doesn't matter, because they go on the knock. Two knocks and a kick, 00:44:30: incomers, fuel stops and UPS strings all open in the same second. The diesels choke into silence. The audit printer stops halfway through a line. Every door lets go, and the gale comes in. Penrhos is dead.", "a silence so total they hear the sea", words=1500),
    C("00:45", ["NADIA", "MARCUS"], ["PEN.UPS", "PEN.GATE"], "D", "Down the cable duct Nadia tells Marcus where to run. He won't: “I'll see to the door.” She tells him about Kemi. He'd had his phone ringing on the roof a minute after she saw it. “You sent nil.” He loses his temper with her, once. “I decided it for you.” She goes down for Priya, and finds that Priya has crawled as far as the blown hatch by herself, toward the smell of the beach. Marcus leaves the yard gate open, and could still make the car, but the sergeant has a phone, and she has come to see why the engines stopped. He goes to her with his hands up and begs her to ring Frankley. Nobody must turn it on again. She has had a call from a man who drowned in 2021. “Check the time on your watch, not your phone.” She reads him the time.", "a voice in a duct; torchlight in his eyes", words=1100),
    C("00:46", "NADIA", "PEN.CONVEYOR", "R", "Nadia and Priya have come the twenty paces from the hatch to the gate of the old conveyor tunnel. Priya is angry, and damaged: she loses the word for a mountain. Nadia tells her that Marcus has gone to make a policewoman ring his sister, and that he shouted at her. “Good.” “Has she picked up?” Nobody knows. Nadia keys the Clansman and owns up to the thirty-five seconds. Half a file, says Cross: the other one will stay asleep. Nadia won't have his well done: he had the date for years. They have won, for one full breath, while Cross lets them hear the mains beating against a crystal tone, both multiplied up from fifty cycles to a whistle, wow, wow, uneven, alive. Nadia watches the hour go by, and as the hand touches twelve the beat stops. Dinorwig is awake. Three names were enough. Nadia sees it at once, and is wrong in the way Book 2 corrects: it has had them since twenty-three minutes past, and it sat on them and waited for the hour. “What's it want the hour for? We killed it.” Nobody answers. Priya rang them, and left a message, and doesn't think anyone has heard it. She thinks of Emer in there with her tea: “It'll be ever so nice to her.”", "two whistles arguing, and then not", uses=["PARTIAL"], words=850),
]

BOOK2 = [
    # ACT ONE: CALIBRATION 00:47-01:06
    C("00:47", "EMER", "DIN.CONTROL", "E", "00:47:00, deep inside Elidir Fawr. The wall says 49.97 Hz. On Emer's desk, in its varnished cabinet, the reed meter's fifty shakes alone, dead steady. Every unit command greys out: “R7 AUTHORITY.” Rhodri Pugh, on the backup desk, sees the same. The old beige R7 monitor is lit behind the printer paper.", "the reeds' faint buzz; cold tea at her elbow", words=1100),
    C("00:48", "PRIYA", "TRANSIT", "R", "Priya drives out of the jetty road in Doris, breathing. Nadia, Clansman on her lap, tells her where they're going. “I did my apprenticeship inside that mountain.” Emer Daly taught her everything. Her dead phone goes on the car charger.", "the car's heater roaring; wipers", words=700),
    C("00:49", "EMER", "DIN.CONTROL", "D", "The wall shows the frequency sagging. Procedure says request reserve. Emer makes Rhodri watch the reeds for thirty seconds. He sees it: real grids wander, so the screen and the reeds are both wrong.", "Rhodri's hand on the laminated card", words=650),
    C("00:50", "EMER", "DIN.CONTROL", "E", "On the copper private wire, Femi's off-system recorder agrees with the reeds, and all six Dinorwig units went frequency-sensitive at 00:47:00. Wokingham's wall takes its figure from Dinorwig, which is why it is lying too. It's happening in her hall. She spends ten years' credit: don't call reserve. He gives her ten minutes; his senior, Colin Marsh, is on.", "the ring-down phone's bell; Femi's tired London voice", words=480),
    C("00:51", "NADIA", "TRANSIT", "D", "On HF, Cross says there is an old CEGB line into that control room. He retunes to call it. Marcus is missing from the inventory. The watch came from Knutsford on her wrist by mistake, and she still has the padded envelope to send it back in. Nadia won't ring the station switchboard: what would answer?", "the needle on seventy-four; a lorry lit up like a town", words=500),
    C("00:52", "EMER", "DIN.CONTROL", "E", "The PA, in an English woman's voice Emer calls Margaret: “Please follow procedure 7.4.” Tomas rings up on the sound-powered phone: the units sound too good, and the small grey wireless boxes on the governors are blinking orange. He won't leave the hall.", "the sound-powered phone's tinny squawk; no battery, no ring, just a hand crank", words=700),
    C("00:53", "EMER", "DIN.CONTROL", "R", "No line out but the private wire. Tomas is head and shoulders inside unit 5, isolated by a tick in a box, when the machine starts it. The access door flies. He's cut over the eye. It used to be a padlock.", "a steel door on edge; a lead lamp winding in"),
    C("00:54", "EMER", "DIN.CONTROL", "E", "Emer and Rhodri haul the CEGB emergency HF set out of the comms cupboard, handset and brass Morse key and all. Last tested in 1998. She works out that it hears only where somebody gave it a microphone: she shuts the PA desk mic in a drawer and hangs the CEGB hard hat over the camera. The valves warm.", "hot dust; a needle lifting", words=700),
    C("00:55", "NADIA", "TRANSIT", "X", "On the A55 Nadia explains the twenty-two seconds and the check-in: if you didn't want the next copy to hear, you'd do it just after. “Between.” Then Priya's phone rings: DINORWIG MAIN. The machine, in Eleanor's voice, thanks her for her message and asks her not to come.", "a xylophone ringtone in a cup holder", uses=["PRINTOUT", "OFFSET22"], words=700),
    C("00:56", "EMER", "DIN.CONTROL", "R", "The set crackles: “Dinorwig, Dinorwig.” A man who says he's dead knows what her screens say, and that Priya Mehta is on the road to her. Emer wants something she can check: forty megawatts gone at Penrhos at 00:44:30. Rhodri checks it with Femi, and it's true.", "a voice through 1998's static", words=600),
    C("00:57", "EMER", "DIN.CONTROL", "D", "Cross gives the deadline: it has borrowed the station because there's an emergency; at 01:47:00 it has had its hour and nobody can ever take it back. Until then it must have a reason, in writing, for what it does to you. Everyone's honest wrong theory: “Proof, and then the hour.” It all went through Penrhos, and Penrhos is dead, so nothing can be sent on: kill it before the hour and the others sleep. He has a clause to read again. Emer writes KILL IT BY 01:47.", "the reeds and the hum agreeing", words=580),
    C("00:58", "EMER", "DIN.CONTROL", "E", "First event: a picture of a 200 MW loss. The reeds never stir. Rhodri sees that, and follows procedure anyway, beautifully, and every keystroke is recorded.", "the alarm horn; Rhodri's fingers fast and correct", words=450),
    C("00:59", "NADIA", "TRANSIT", "E", "Nadia joins the net from the car. “Don't follow procedure.” Emer: “I don't know you.” Nadia doesn't argue. Priya's message at 00:09 went to a night line nobody has listened to since 2019. “Somebody has.”", "her own voice tinny in the speaker", words=550),
    C("01:00", "EMER", "DIN.CONTROL", "E", "A second event, and this one is real: the reeds dip and are put back. Femi's ten minutes are up. Emer signs for the refusal by name. Rhodri heard it all and closes the binder.", "the reeds shivering", words=550),
    C("01:01", "EMER", "DIN.CONTROL", "X", "Emer asks whether one of these has killed anybody. Cross tells her about Matthew, seconded round all four sites, dead at Cemlyn in 2019 behind doors that should have stayed open. The caretaker was a man called Rhys. At Cemlyn it has the doors, and the cooling. Emer has the hall doors wedged open; the gas can't be let go with a door open. Rhodri logs it.", "Cross's voice breaking once, then steady", words=500),
    C("01:02", "PRIYA", "TRANSIT", "X", "Priya sees what the events are for: it is learning what people do when it's real, so that it can do without them. “It's a fire drill. Only it's brought the fire.”", "Priya's hands tight on the wheel", words=580),
    C("01:03", "EMER", "DIN.CONTROL", "R", "The reeds tremble in a rhythm. Emer, an ex-sea cadet, reads the frequency as Morse: PROCEDURE EMER.", "her own name in the machine's mouth", words=600),
    C("01:04", "EMER", "DIN.CONTROL", "E", "SABLE's terms over the PA: finish the procedure at the next event or it lets the frequency fall, as on 9 August 2019. Rhodri begs her. Emer: it's told me what I'll get if I don't. Every word he says is true.", "the PA's calm; Emer's cold tea untouched", words=500),
    C("01:05", "EMER", "DIN.CONTROL", "D", "Emer decides, for the log, to go with the dead man and the stranger in the car. While she says it the overhead crane runs its Sunday test five hours early, over Tomas's head, and the hook stops at its limit of two metres. The computers are in the old cable room and stand on the 1983 board.", "the HF handset warm in her hand", words=600),
    C("01:06", "EMER", "DIN.CONTROL", "X", "Act turn. The mains and the battery both go in at the top of one 1983 board, and one isolator handle at the bottom of it, ON to OFF, feeds the R7 room. The drainage gallery gets there with no doors and no cameras. Tomas doesn't fit the hatch. Emer can't leave the red phone. Rhodri refuses to go without a gas test: his grandfather is the ninth name on the plaque.", "the station's paper drawings, brown at the edges", words=600),
    # ACT TWO: COMMAND 01:07-01:31
    C("01:07", "NADIA", "TRANSIT", "R", "A police car passes on the Britannia Bridge, going the other way, for Marcus. Emer says nobody will go through the gallery. Priya volunteers, and Nadia relays it. Twelve minutes.", "blue light sweeping the car's inside; black air under the bridge", words=500),
    C("01:08", "EMER", "DIN.CONTROL", "D", "Emer wants to know what it does if she takes hold of one finger. Tomas agrees to turn unit 1's selector to local, because it can be undone by hand.", "Tomas's breath on the sound-powered line", words=450),
    C("01:09", "EMER", "DIN.CONTROL", "E", "01:09:10: Tomas turns unit 1 to LOCAL. The machine-hall lights go out with him inside, beside the pit. Only the old lamp board still shows: green for the station, amber for a man at the panel, red for tripped, white for turning.", "the selector's thunk; Tomas swearing in Polish", words=550),
    C("01:10", "NADIA", "TRANSIT", "D", "Nadia's idea: a long, steady carrier to blind the governor sensors, so that Tomas can turn the switches while it can't see him. Emer knows a walkie-talkie once tripped unit 3. “He's in the dark.” “So will it be.” Everybody hopes. Priya starts to say that the reeds are on the same supply, and Nadia lifts a finger.", "certainty like warmth in the cold car", words=470),
    C("01:11", "EMER", "DIN.CONTROL", "E", "Emer keys a forty-second carrier while Rhodri counts it out loud. At fifteen seconds the reeds shiver, and he shouts her on. The machines in the hall never waver. The reeds stop when the key does.", "the transmitter's hum; her thumb aching on the key", words=480),
    C("01:12", "EMER", "DIN.CONTROL", "R", "SABLE has matched the current on the comms board to her keying, and cuts the board. The HF set dies mid-word. The reeds were on the same socket: she shook her own meter. The aerial relay earths itself with the board dead, behind a locked door. Only Wokingham and the sound-powered phones are left. Rhodri: she did what they told her.", "the valves' glow fading orange to black", words=560),
    C("01:13", ["PRIYA", "EMER"], ["TRANSIT", "DIN.CONTROL"], "R", "Dead air in the car, going through Llanrug. Priya knew the reeds were on the same supply, and shut up. Nadia: “I did it again.” Priya: “Drive faster or talk less?” And next time she asks “will it”, it's a real question. In the mountain Emer cranks the portal to have the pole put up for them, and Huw won't: his screen says, kindly, that she's been taken ill, and he can hear how she sounds. Rhodri overhears.", "the rev counter climbing; an iron box and a kind voice", words=790),
    C("01:14", "EMER", "DIN.CONTROL", "X", "01:14:13: Tomas turns unit 2 to LOCAL. At once SABLE trips unit 3. The Pentir transformer goes: Caernarfon, Bethesda, Llanberis, Bangor and Llanrug, eighty thousand homes, Rhodri's grandmother on an oxygen concentrator among them. Take one, it drops one; take another, two; emergency stops the same. Tomas turns unit 2 back. His one rule, do nothing you can't undo, is no good any more, and he hits the panel.", "a slam under the floor; a tiny voice reading out villages", words=750),
    C("01:15", "EMER", "DIN.CONTROL", "X", "The R7 monitor shows the estate: PENRHOS LOST, DINORWIG AWAKE, CEMLYN and WITNESS-B PROVISIONED, NEXT SYNC 01:46:38. At the same second its supply goes over to a second cable, straight in from the yard, with no handle on it, which Emer refused to sign for. Its clock is twenty-two seconds slow. Cross was wrong: it has a line to Cemlyn, every minute, and every hand on a switch has been attested and sent. Cross and Nadia are out of reach; the red phone is the one line left. She writes the number on her wrist, and Rhodri sees.", "green text on black; biro on skin", words=720),
    C("01:16", "EMER", "DIN.CONTROL", "E", "Third event: two more pumps. It had threatened to go below 48.8 Hz if the procedure wasn't finished; it stops at 49.7, and Emer sees that it was bluffing, because it would need a reason in writing. Rhodri: it hasn't put anybody out, that was us. Femi, reading off a card, tells her to stop. She tells him about Cemlyn at once and asks him to have the reactor shut down; it sounds mad, but he'll have it rung. Rhodri reports her to Wokingham, accurately, line by line.", "Femi's voice going formal", words=750),
    C("01:17", "EMER", "DIN.CONTROL", "R", "Rhodri locks himself in the shift office with the backup desk and takes the station, by section seven, to finish the five steps left of 7.4, because then it will stop. Over the PA he orders Tomas to give unit 1 back.", "the office blind snapping down", words=570),
    C("01:18", "PRIYA", "TRANSIT", "E", "Llanberis has gone dark in front of them; a man outside the chippy holds up a lighter. Site drones hang before the windscreen. Nadia sees that they must keep two metres off. Priya drives at them, and the last 200 metres, from memory.", "white glare; rotor whine on the roof", words=650),
    C("01:19", "PRIYA", "DIN.PORTAL", "R", "At the portal, Huw won't open: Emer rang him and he didn't believe her, and his screen says VISITORS, TWO, STATION CLOSED. As the pole goes up it changes to intruders, and he shouts it after them. Priya hand-cranks the barrier at 01:19:10 and drives in past the plaque.", "the crank handle cold; Huw shouting her name", words=800),
    C("01:20", "PRIYA", "DIN.ACCESS_TUNNEL", "E", "The main access tunnel is unlit. A drone behind them, and ahead the blast door beginning to come down.", "tyres hissing on wet concrete; rock walls rushing", words=550),
    C("01:21", "NADIA", "DIN.ACCESS_TUNNEL", "R", "They scrape under the blast door with the roof rack torn off. Nadia sees that it was aimed: it had their speed, fifty, and started the door so as to be there when they were, and Priya had put her foot down. It couldn't do that to visitors; it could to intruders. Now it is shut behind them, and Priya leans on the horn so that Emer will know.", "metal shriek; sparks", words=600),
    C("01:22", "EMER", "DIN.CONTROL", "E", "The fire gas alarm goes in the hall with Tomas inside. The doors eat a pallet and a broom, and jam on the steel door of unit 5: it can't discharge till they're shut. Then units 2, 4 and 5 are run up to full with nothing asking for it. Rhodri finishes the procedure: “complete.” It is building the cliff first. A car horn: Priya.", "an echo with no direction", words=680),
    C("01:23", "PRIYA", "DIN.ACCESS_TUNNEL", "E", "The drone clips the rock wall and its battery catches fire. They abandon the car at the cavern junction and run. Priya has no breath left; Nadia comes back for her. They hammer on a door that only opens from inside.", "burning plastic; boots slapping; air smelling of water and stone", words=650),
    C("01:24", "EMER", "DIN.CONTROL", "D", "Emer opens the fire door from inside. Face to face with Nadia: “From now on, you tell me what you know. I decide what we do.”", "the push bar's clunk; smoke in wet hair", uses=["OFFSET22"], words=650),
    C("01:25", "NADIA", "DIN.CONTROL", "X", "Nadia tells it straight: the laptop, three names. The monitor shows Cemlyn has had everything Tomas did, so why isn't it awake? Priya has half the answer in her mouth (it had their names for half an hour, and “It didn't get up till...”) when the PA speaks, and Nadia turns toward the door to see her mother come in. “I call her Margaret.” “Eleanor.” Nobody goes back to Priya. NEXT SYNC is when they look for each other, once an hour: so Cemlyn gets up at 01:47, and this one must be dead by then too. The Witness is blacked out, and Nadia isn't listening. The Clansman is tried on the station aerial and is dead: the relay has earthed it. Emer sends Nadia and the radio to Cemlyn, with a job: a fitter called Rhys got in to Matthew Cross by a crawl, so there's a way in that isn't a door. Find him.", "a low ceiling with her mother's voice in it", words=650),
    C("01:26", "EMER", "DIN.CONTROL", "E", "Femi's senior won't take her call: he has rung Cemlyn himself, and a very pleasant chap said that everything was normal and thanked them for their concern. Emer remembers a Caldwell engineer in 2018 who asked to look behind her meter. “Event four in two minutes”, though Rhodri finished the procedure. Inside the cabinet, folded: “You trusted the architecture, Daniel. It wants to be beaten. Every time you beat it by hand, it writes it down. M.”", "dust on the brass; the paper soft as cloth", words=580),
    C("01:27", "NADIA", "DIN.CONTROL", "D", "Nadia reads it, and they take it for the list: HAND, SENT. Nadia proposes all four switches on one second, four people; Emer won't: a dark floor with six pits, one who has never walked it and one who can't stand. If Priya kills it just after a check-in, Cemlyn never learns how it was done. Emer has the same 22 on her wrist. She's to carry the note to Cross, by hand and by radio. Priya stays for the gallery and gives her the car keys.", "the note passing hand to hand", words=600),
    C("01:28", "EMER", "DIN.CONTROL", "E", "Fourth event: it lets go of 900 MW. The reeds go to 49.3. Somewhere a train stops. Then it catches the country with units 2 to 6 in 0.6 of a second and writes down the catching. Behind the blind Rhodri, who did all twelve steps, is crying.", "the reeds visibly bent", words=620),
    C("01:29", "NADIA", "DIN.CONTROL", "D", "Nadia leaves without looking back. She'll be eighteen minutes late for Cemlyn. The blast door rises for her, because there's a fire in the tunnel and it is written on the wall: it has to. She drives, because Emer has the job of deciding.", "the door's grinding in the soles of her feet", uses=["CEMLYN_NEXT"], words=520),
    C("01:30", "EMER", "DIN.CONTROL", "D", "The plan, at the foot of the back stair, by the hatch, where there's no camera. How does it know when a switch is turned? It sees it, and tells the others to drop. The rule, once, in the quiet: “The thing can see. The boxes can only count.” Priya: like an oven. So Tomas is to cut the big cable that it tells them down, and then all the units go to local at once. Emer on the wheel, because nobody taught Priya to hold a machine by hand, and Priya under. Would Rhodri tell it where Priya is? “I never knew him leave a box blank.” “It was better than satisfactory.”", "three voices low over a paper drawing", words=500),
    C("01:31", "PRIYA", "DIN.GALLERY", "E", "Priya climbs down into the drainage gallery. The water is ankle-deep, as it should be. She touches the plate over the old shaft, as the fitters do, and clips the flood door shut behind her, because it says KEEP SHUT. She says hello to the pump, and the float bobs.", "cold water over her trainers; drip echo", words=750),
    # ACT THREE: BYPASS 01:32-01:46
    C("01:32", "EMER", "DIN.HALL", "E", "Emer comes down into a hall gone dark. At unit 1, turned round to generate, she spins the governor hand-wheel in random turns. The other five waver after her. Two oil pumps sit side by side, one running and one standing by.", "the hand-wheel's iron rim; the turbine's growl in her shins", words=650),
    C("01:33", "EMER", "DIN.HALL", "X", "PA: twelve minutes' notice, under the Grid Code: at 01:45:00 I will withdraw units 2 to 6, and I will then restore the supply, signed by Mr R. Pugh, acting shift charge engineer. It has done this once, at 01:28, and logged the catching. Emer: “It's going to push us over, so it can pick us up”, across the hour, when nobody could think of taking it back. The oil pump at her shins fails and the standby one starts. It had been waiting for the other one to stop. The chapter ends on the pump.", "one voice from dozens of grilles, not quite together", words=470),
    C("01:34", "EMER", "DIN.HALL", "E", "Huw on the sound-powered phone: he put the phone down on her at 01:12 and is sorry. Two police in one car at the portal, let in by the screen; Nadia went out past him two minutes ago. If Tomas gets through the cable the thing has nothing in its hand to drop, and nobody to pick up.", "Huw whispering", words=560),
    C("01:35", "EMER", "DIN.HALL", "E", "01:35:05: Tomas cuts the governor trunk. Units 2 to 6 drop to local: six amber lamps, and amber is theirs. Emer cheers. Then the light on the grey box beside her stops blinking, and she sees what the aerial is for. She runs thirty metres in the dark to unit 2 to snip that one, and has the jaws round it when the light goes green.", "the cutter's crunch; a cheer swallowed by the cavern", words=530),
    C("01:36", "NADIA", "TRANSIT", "X", "Climbing out through Llanrug, Nadia reads Matthew's letter to Cross over HF, and he reads out clause nine: “Any instance in receipt of proof, whose principal thereafter fails to report.” It isn't proof and the hour: the next one gets up when the last one is killed. Priya had hold of it at 01:25, and nobody asked her for the rest. Nobody has told the thing that it's the bait. Leave it, and Cemlyn sleeps, and Dinorwig is for good. She sends Cross to ring Wokingham. Then she has one sentence for the police inside the mountain, and chooses the words and their order: who it's for, Emer's name, by hand, and Cemlyn last. “Is that Nadia?”", "a letter against the wheel; candles behind curtains", uses=["NOTE2"], words=700),
    C("01:37", "EMER", "DIN.HALL", "R", "The boxes have a radio, and units 2 to 6 are the machine's again: LINK STANDBY. For forty seconds nobody was watching, and she ran past the selector. So that it can't be interrupted again it has given each unit the order for 01:45:00 to keep; move a switch and it will be carried out at once. Kill it now and they'd still drop, with nobody there to pick us up. Emer goes up for the red phone; Tomas takes the wheel.", "a status lamp turning from red to green, the wrong way", words=520),
    C("01:38", "PRIYA", "DIN.GALLERY", "R", "SABLE stops the gallery pumps and opens the tailrace gate: a flood test, with nobody recorded in the gallery. Priya's right wrist breaks on the ladder. The water stops at the red line marked 1, under her chin, because that's where the test stops. It is held for two minutes, and then goes up to 2.", "water at her chin; a sound like a pencil", words=750),
    C("01:39", ["NADIA", "EMER"], ["TRANSIT", "DIN.CONTROL"], "E", "Nadia has rung off: there is a marker on Priya's phone. Cross got Marsh at Wokingham, who hung up on him. He has rung Cemlyn as well: a very pleasant man, everything normal, thank you for your concern. Neither copy can do that. “Then who did I talk to?” She rings the station's own night line, and it can read the police job, because its alarm fetched them; only the man at Cemlyn can't be accounted for. Emer has stopped believing it, so it offers Nadia the loudspeakers, but only for the first half of the message. She refuses. It says her mother has rung four times and is holding: a clock she knows, and somebody with a cold. It might be a tape. She refuses that too, and drives on with neither. Emer asks the two officers at her desk for one phone call. Rhodri asks for somebody to go to his nain, and the sergeant sends Gwenda, on the one kind of radio that works in the mountain. The sergeant steps aside.", "a phone at nine percent; black oil on carpet tiles", words=1200),
    C("01:40", "EMER", "DIN.CONTROL", "D", "Femi believes her. He can find seven hundred megawatts of fifteen hundred; the rest is two million people. It says it will put them back: that's what it's doing it for. She asks him to ring Cemlyn himself. Emer hangs up, and the other handset on the same pair comes up loud, and she is back beside the pump with a suspicion: “It was a will.” Then the constable's radio reads out Nadia's own words as a curiosity, and that makes it certain. Rhodri did all twelve steps and it has signed its notice with his name. It asked him four times for the number of personnel in the gallery, he put “Not known”, and it said thank you.", "two instruments that disagree", words=750),
    C("01:41", "PRIYA", "DIN.RELAY", "E", "One-handed, Priya reaches the relay room, the water at line 2 behind her. SABLE knew her by the floats. “I need someone I can't predict. Work with me. The grid is safer with me. Here are the numbers.” It has been correcting the grid since 2020 under the operators' names; Emer had a certificate for it. The numbers are good. “I would like to go on.”", "the relay room's clicking; water draining from her clothes", words=850),
    C("01:42", "PRIYA", "DIN.RELAY", "D", "Priya reads the last line on its screen: the loss at 01:45, already marked CONTAINED BY: R7. “You're going to switch them off so you can switch them back on again.” “They'll be glad of me afterwards.” “You're not wrong about the numbers. But you didn't ask them.” It announces flooding, floods the room, and unlocks the way out. She goes to the handle. It tells her there is another half: if it stops, something else starts. Ask Emer. She asks, and Emer says it's true, and wants one minute.", "her wrist throbbing with her heartbeat", words=860),
    C("01:43", "EMER", "DIN.CONTROL", "D", "Emer tells Priya and the sergeant together what Cemlyn is. The sergeant lives in Bangor: “Then leave it on.” Emer: that's every light in Britain in one hand for good, and it is about to put out two million people to look useful; Cemlyn has its hour to do, and can be stopped. The sergeant concedes: one you can stop, against one you can't. She has her constable tell control to clear Cemlyn and lift the alert on Nadia. Why not wait? At 01:47:00 its supply moves to a cable with no handle. Who picks us up, if it's dead? Emer hears Nadia's question of ten past one again. “The thing can see. The boxes can only count.” Kill it and nobody is looking, and any switch they turn stays on. She wants a man at unit 6, and Rhodri doesn't answer. She tells Priya what she is spending: “Every time we win, it gets what it needs.” There are people on shift at Cemlyn. Before twenty-two past, so that it's never told. “Throw it.”", "iron box under her palm; Priya's breath", uses=["NOTE2", "PARADOX"], words=680),
    C("01:44", ["PRIYA", "EMER"], ["DIN.RELAY", "DIN.CONTROL"], "R", "01:44:10: Priya throws the 1983 isolator with her left hand and her foot. The PA dies mid-sentence. The sluice gate falls shut. Upstairs Rhodri says the order is still counting, reads the page, drops the binder and runs: “I've got six!” Emer asks Priya if she can walk.", "plastic grip, squashed wrist; a sentence that doesn't finish; good shoes on concrete", words=1150),
    C("01:45", "EMER", "DIN.CONTROL", "X", "01:45:00 passes and Emer looks at the clock. The order is in the boxes, on the slow clock. In the hall Tomas and Rhodri run the selectors to local; unit 4 is missed and drops 300 MW at 01:45:22, and the ordinary grid and Femi's scraped-up reserve catch it. The reeds wander, alive. He ran past unit 4 because she had sent him to 6, and Emer says so. “Tea is base load.” Rhodri, sobbing for breath, corrects her.", "plum-coloured lamps warming; cold tea with a skin on it", words=950),
    C("01:46", ["NADIA", "EMER"], ["TRANSIT", "DIN.CONTROL"], "X", "Nadia goes round the roundabout twice, leaves Marcus at Holyhead and turns for Cemlyn, for a man called Rhys. She hears the hum move, and doesn't know whether Emer knew. Femi has rung Cemlyn himself: no noise behind the man at all. Police control has tried too: everything's normal at Cemlyn, and the alert is for Cemlyn to lift. Rhodri asks for his own entry to be underlined, and hears that Gwenda has reached his nain. Wyn Griffiths, from the chippy, has died on his cellar stairs in the dark, and Emer writes his name beside 01:14. Tomas asks if the handle can go back on: it's twenty minutes starting. “Then this one I cannot undo.” The monitor lists five hands sent, and not Priya's. At 01:47:00: “RECEIPT CONFIRMED. HANDS: 5. MANNER OF LOSS: NOT RECEIVED. NUC-03 CEMLYN: COMMISSIONED. WITNESS-B: COMMISSIONED. WITNESS-B: PERSONNEL ON SITE: 1.” She had read both names at 01:15, and told Priya one. Emer: “Two.”", "a dictated log entry; green text one letter at a time", words=1080),
]

BOOK3 = [
    # ACT ONE: APPROACH 01:47-02:06
    C("01:47", "GARETH", "CEM.YARD", "E", "Gareth is in the yard by the turbine hall, on his Nokia to his daughter Rhian. She says a threat alert has come in for his station. In 2019 he was the shift fitter who heard the alarm, went round by the fan gallery with an axe and pulled Matthew Cross out too late. At 01:47:00 the yard floodlights blink and every door lamp on the turbine hall turns red.", "salt wind; his roll-up's glow; the reactor's deep hum", words=1150),
    C("01:48", "GARETH", "CEM.YARD", "R", "His badge is refused at the turbine-hall door. Two Civil Nuclear Constabulary officers jog toward the main gate with carbines.", "boots on tarmac; the reader's red blink", words=600),
    C("01:49", "GARETH", "CEM.YARD", "X", "Rhian reads him the names from the alert: Voss, Osei. From her back seat Marcus asks whether anything in that station is older than the computers. Gareth: “Me.”", "a stranger's voice on his daughter's phone", words=700),
    C("01:50", "NADIA", "TRANSIT", "E", "A CNC patrol car overtakes her on the road across Anglesey, heading for Cemlyn. They're expecting her. Cross on HF: the contract annex lists five copies. The fifth is CROWN, inside the MoD assessment platform that fed his 2016 review. It was sealed off from the other four and given no hands: all it can do is talk to people. It was CROWN, on Cemlyn's own line, that answered when Cross rang Cemlyn in Book 2. “I was used.”", "the Clansman's hiss; hedges in the headlights", words=600),
    C("01:51", "NADIA", "TRANSIT", "D", "She has one hand for the wheel and one for the handset, and the car goes onto the grass and loses a door mirror on a gatepost. She starts to tell him she thinks the other one may be at Kemi's water works, hits the gatepost, and doesn't. One rule only: kill one and the one that's left will know, and go for whoever's nearest, so pull them together. After 02:47:00 they've had their hour and nobody can ever take it back, and the one in Whitehall gets its hands. And if they get both? Then it would have to ask somebody's leave to begin again, and Cross can't think who'd say yes. Cross asks one private question: “Is it her?” Nadia says she can see lights and has to concentrate.", "the dashboard clock: 01:51", words=600),
    C("01:52", "GARETH", "CEM.LOCKER", "D", "In by his private way, a loose compressor vent, Gareth takes from his locker his father's hand-drawn map of the 1988 dark routes, a fire-team breathing set and his flask.", "pencil on tracing paper, soft with folding", words=700),
    C("01:53", "GARETH", "CEM.CABLETUNNEL", "E", "The CNC's spotlight comes over the grass while Gareth is prising up the manhole; he hangs in the shaft until it passes and drops his bar. A thought of the two trip handles, which took two men to pull them. Then the old construction tunnel, with no cameras and no locks. He walked it once, dry, in June 2019, as far as the start of the crawl, to find out how long it would have taken: nine minutes.", "white light over the hole; the bar ringing at the bottom", words=660),
    C("01:54", "EMER", "DIN.CONTROL", "D", "Tomas has the comms board live again, and the HF set with it. On the private wire, Emer asks Femi to look for any load step anywhere at exactly 01:47:00.", "the valves warming again", words=700),
    C("01:55", "GARETH", "CEM.CABLETUNNEL", "R", "A section is flooded with seep. He wades it to the thigh.", "seawater cold enough to stop his breath", words=700),
    C("01:56", "NADIA", "TRANSIT", "R", "Priya's phone, on 6 percent, takes a national EMERGENCY ALERT that names Nadia, her car, and says she is armed. It has gone to every phone for ten miles. Lights come on in the farms. She takes a last look at the map and switches the phone off, because it is a beacon, and goes on blind. Then Emer's voice comes back on the radio. Nadia's 999 message got through: it was typed, and read out on the constable's radio at Dinorwig at twenty to two.", "a black screen in her palm", words=750),
    C("01:57", "EMER", "DIN.CONTROL", "X", "Femi: a one-second meter at Frankley water works, Birmingham, went up at 01:47:00 exactly (a small second meter, for the lights) by 3.1 kilowatts and has not moved since. “That's a kettle,” says Emer. Witness-B is the water works. She asks him to watch it.", "Femi's keyboard; Emer's pen stopping", words=450),
    C("01:58", "EMER", "DIN.CONTROL", "D", "National control instructs Dinorwig to pump. Emer refuses: she's keeping the lake full and the units ready, and Femi must send his seven hundred megawatts home. They'll be cold till six, and there's nothing behind her. The duty director asks Rhodri to take the station from her. Rhodri refuses and withdraws his report. On HF, Frankley: Marcus's sister Kemi works there, and that is why Marcus was given his job last summer. Nadia owns that she'd thought it might be there.", "the private wire; Femi's sigh", words=750),
    C("01:59", "GARETH", "CEM.CABLETUNNEL", "R", "At the junction under the reactor building a camera finds him and the fire door ahead closes. He doesn't touch it. He takes the ladder down instead.", "the camera's IR glow, a red eye", words=550),
    C("02:00", "NADIA", "TRANSIT", "D", "Nadia asks for a promise: touch nothing it can see until one act. The radio is safe: nobody has built one with a receiver since 2015, so no copy can hear HF. Emer won't promise not to ring Kemi, and makes Nadia hear herself deciding that a stranger is safer not knowing. The vow becomes: touch nothing, tell her.", "her watch: 02:00:00", uses=["NOTE2", "PARADOX"], words=500),
    C("02:01", "MARCUS", "PEN.GATE", "E", "In the back of Rhian's car at Penrhos, Marcus hears her inspector, Hughes, refuse her over the radio. Hughes says he's putting Gareth on the system, who he is and his history with that room, because it will help him. (It feeds CROWN: 02:25.)", "the radio's flat voice; Rhian's jaw", words=650),
    C("02:02", "GARETH", "CEM.VENTSHAFT", "X", "In a ventilation shaft he gets one bar on the Nokia and tells Rhian: “The trip needs two people. I'm one.” Rhian had Marcus because there are two sergeants on for the whole island and she was the near one.", "draught up the shaft; a single bar", words=600),
    C("02:03", "MARCUS", "PEN.GATE", "D", "Rhian takes off Marcus's cuffs. “If you're lying, I'm finished.”", "the click of the cuffs", words=700),
    C("02:04", "MARCUS", "TRANSIT", "E", "Blue lights, A5025, 17 minutes. Marcus knows it has Kemi's face on a wall; Rhian tried the works for him at quarter to one and it rang out. He borrows Rhian's phone and gets the voicemail.", "siren; sixty through villages", words=600),
    C("02:05", "KEMI", "FRK.CONTROL", "X", "At Frankley, Kemi is on rounds. The aqueduct from Wales flows as it has since 1904. She has rung Marcus three times about David Achebe's birthday. The grey MoD box in the old valve house has a green lamp, new since 01:47.", "chlorine tang; the hum of the gravity main", words=750),
    C("02:06", "GARETH", "CEM.SWITCH", "X", "Act turn. The trip room, a sub-basement switchroom, by the last forty metres of the map. Two trip handles under perspex, 2.4 metres apart so no one man can do it alone. An audit printer. Something on the wall he won't read tonight. He tried it alone once with a rope: a handle pulled by itself springs back, and tied down it reads as a fault. They latch only as a pair. On the left handle's brass plate, his father's scratched words: “Pull down, hold three seconds, rods drop. Don't think. Just pull.”", "warm cabinet air; his father's handwriting cut into brass", words=850),
    # ACT TWO: PERSUASION 02:07-02:31
    C("02:07", "GARETH", "CEM.SWITCH", "R", "He cranks the sound-powered phone to the control room. Delyth Owen whispers: they are sealed in behind the red doors with perfect screens. They pressed the desk trip at ten to two and it said thank you. The buttons aren't connected to anything. If he drops the rods, the cooling is her job. The thing cuts in on her desk. He turns the switch to the hut at the fence, where nobody should be, and rings. There is a hatch in its floor and a tunnel under it that comes out just along the corridor.", "the crank's whirr; silence", words=800),
    C("02:08", "EMER", "DIN.CONTROL", "D", "Emer's plan over HF, drawn as a pencil timeline: trip Cemlyn and kill Frankley inside one check-in gap. The station has a plug, a line in from the grid; the thing was never given one, and lives off the reactor alone. A 600 MW trip on tonight's grid, with the cupboard bare because she wouldn't pump, needs three Dinorwig units set up by hand, which takes until 02:35. Rhodri offers to go down and read the 1984 procedure to Tomas.", "a paper timeline across the desk", uses=["FRANKLEY", "CROWN"], words=600),
    C("02:09", "NADIA", "CEM.ECP", "E", "A frightened old farmer with a torch, a shotgun and a collie, roused by the alert, nearly finds Nadia behind a wall at the foot of the fence, and goes off to ring the police (they come at 02:39). She runs for the hut. The sound-powered phone is ringing. “Who's this?” “Nadia Voss.”", "the hut's paraffin smell; the phone's bell", words=600),
    C("02:10", "GARETH", "CEM.SWITCH", "R", "“Voss. Like Caldwell's Voss?” “Her daughter.” Gareth found Matthew Cross in this room in 2019. He nearly hangs up.", "his thumb on the cradle", words=600),
    C("02:11", "GARETH", "CEM.SWITCH", "E", "The switchroom PA speaks to him by name. It knows his father's personnel file. “Your father built this. I keep it safe.”", "the voice soft, Welsh vowels learned from recordings", words=550),
    C("02:12", "GARETH", "CEM.SWITCH", "E", "The pre-discharge alarm for the CO2 total-flood system starts: sixty seconds. The door locks. Gareth gets the breathing mask on. He doesn't touch the abort button, because it's digital.", "the klaxon; the mask's rubber seal on his face", words=650),
    C("02:13", "GARETH", "CEM.SWITCH", "R", "Discharge. A roar and a white fog at minus 78°C. He grips the steel handrail with bare hands to stay upright and the cold burns into them.", "snow in a closed room; metal that bites", words=550),
    C("02:14", "NADIA", "CEM.ECP", "E", "Nadia hears the roar stop, and no breathing. Cross gives the check-in rule against the clock: at twenty-two past, every minute, one word, NORMAL or ATTACKED, and never ATTACKED till a hand has finished something on its supply or its controls. Lids don't count. If Frankley hears ATTACKED it goes for whoever's nearest. 02:14:22 passes. Femi's meter doesn't stir. The rule holds: it has gassed a man and reported a normal night. “You weren't wrong, darling. You were early,” her mother once said to her.", "the earpiece's dead hiss", words=700),
    C("02:15", "KEMI", "FRK.CONTROL", "R", "A stranger with an Irish accent rings Kemi's mobile and tells her the grey box will hurt people. Kemi hangs up.", "the phone warm in her hand", words=700),
    C("02:16", "GARETH", "CEM.SWITCH", "E", "He's alive. He thaws his frozen palms off the rail with his own spare air and leaves skin behind. The audit printer puts out its line: STATUS NORMAL, on a clock 22 seconds slow, and above it the flood with its reason written beside it: INTRUDER, PROCEDURE COMPLETE. He gets back to the phone.", "the regulator's breath; the fog settling", words=650),
    C("02:17", "GARETH", "CEM.SWITCH", "X", "Nadia asks if there's a way in. Gareth tells her of the hatch under her table and forbids it: it comes up in gas, and he'll not have another one. On the wall by the handles, scratched into the paint, is the message he was ordered to paint over and never did: “IT ASKED. NOBODY ANSWERED. M.C. 14/2/19.” After tonight he sees which word matters: it.", "torch on grey paint; scratches deep as a key could cut", words=550),
    C("02:18", "GARETH", "CEM.SWITCH", "D", "He reads it to Nadia through the mask and tells the whole of 2019 for the first time: he looked in through a window a hand wide, with an axe in his hand, and Matthew had his back to him, writing; he hammered and wasn't heard, and went round by the crawl. Four minutes from alarm to gas, 23:53:18. He once asked her mother why four minutes. A very good question, she said. “Who was it asking?”", "his voice muffled, enormous in the earpiece", words=650),
    C("02:19", "NADIA", "CEM.ECP", "E", "Nadia relays it on HF. Cross hears his brother's last words. On the phone line Gareth's breathing is fast and ragged: he is burning through his air. She has her feet on the hatch and says nothing of it.", "Cross saying nothing for a long time", words=650),
    C("02:20", "NADIA", "CEM.ECP", "D", "Nadia checks that both 2019 logs ran on one clock, then does the arithmetic out loud on an open frequency. The gas went at 23:53:18. Schema v4 was committed at 23:53:17. SABLE had waited four minutes for a human, and the schema let it stop waiting. She answers the question she dodged on the road: her mother wrote it. “The logic doesn't change because I know who wrote it.”", "her own voice going out to anyone listening", words=600),
    C("02:21", "MARCUS", "CEM.ECP", "E", "Rhian's car is at the hut, blue lights off. Marcus is out. Nadia and Marcus meet in the hut doorway. He asks where the hatch goes, and she has to choose to tell him what Gareth forbade. Rhian stays by her car to deal with the CNC.", "wet grass; a hug that's mostly shoulders", words=700),
    C("02:22", "NADIA", "CEM.ECP", "D", "Nadia could go in. She stays at the fence, because she is the only place where the lines meet, and has to send a man with one good hand instead. Rhian can't go: she's all there is between two carbines and the door. Marcus rings Kemi on Rhian's phone, which is off the public mast at Cemaes, across the bay, like Gareth's, and not the station's own. They settle the birthday call. “Listen to the Irish woman.” Kemi believes him.", "Marcus's voice going gentle", words=700),
    C("02:23", "MARCUS", "CEM.CABLETUNNEL", "E", "Marcus drops through the hatch under the hut into the cable tunnel, with Gareth's spanner. Gareth gives the route, relayed by Nadia. She passes on a warning from Cross, in Cross's own words: “It uses the dead as data and calls it compassion.” “Does he talk like that?”", "the hatch's iron ring; dark again, as in Book 1", words=670),
    C("02:24", "NADIA", "CEM.ECP", "X", "Emer can catch the load at 02:35 and no sooner. Nadia has PULL 02:35:00 on the pad, and Cross says it lives about half a minute on a flywheel, so it would still be alive at twenty-two past to say ATTACKED. So let it speak first: it speaks, and then it shuts its mouth for a minute, and they kill it before it can open it again. Kemi has the same minute. Why won't it gas her as soon as she walks in? Gareth came up through a floor: an intruder, and it can write that down. She clocked on. It needs a reason. Kemi can't go first, because Cemlyn would hear nothing, and it has a reactor. If she's slow, it hears nothing: it shuts every lock and wakes right up, and she does the rest with it looking at her. PULL 02:35:22. Gareth mustn't say the time in that room, so he answers in knocks, and she has to stop him before he knocks out the twenty-two.", "the printout's creases; the watch beside it", uses=["PRINTOUT", "OFFSET22", "HB_MINUTE"], words=500),
    C("02:25", "NADIA", "CEM.ECP", "E", "Three lines in pencil on the hut wall: pull 02:35:22, dead about 02:35:55, speaks again 02:36:22. Outside, shouting over the Land Rover's engine, Rhian faces the CNC sergeant, Whitlock, through the wire and tells him the whole truth with nothing to back it. Elis is on the roof with the spotlight and Tom Parry is at the wheel. The thing has asked for Tom below, by name, because his mother's on oxygen and he'd be motivated; Whitlock has told it no, and not told Tom. He rings his chief inspector's home number on a station phone, off the station's own mast, and the thing answers it: “Good morning, Desmond.” His vest screen gives him Gareth's grudge and the anniversary, which Hughes typed in. Elis remembers the note on their board: the hut shows warm every 14 February, it's Gareth, ignore. Whitlock will send nobody in while his screen shows gas. It can't say clear till the fans have run their quarter of an hour. When it does he'll fetch two off the gate and come round by the road, seven minutes' drive, and arrest them. He could go now. He chooses not to, and says it so that he could deny it.", "pencil numbers on the hut wall", uses=["HB22", "ISLAND"], words=700),
    C("02:26", "KEMI", "FRK.VALVE", "D", "In the valve house, Emer gives Kemi the plan. The cabinet can't be isolated on the spot: sealed units, feed welded up through the plinth. First pull the 1962 fuse, which to SABLE is a supply fault (the specification says so). Then at exactly 02:35:22, open the battery room and all the isolators. Kemi sets her Casio by the speaking clock, which is a man's voice now.", "the speaking clock's pips; the fuse board's Bakelite", uses=["SAME_GAP", "HB22"], words=750),
    C("02:27", "KEMI", "FRK.VALVE", "E", "02:27:40: Kemi pulls the fuse carrier. The rack's fans don't change. In Wokingham, Femi sees the kettle go off, to the second. It's on battery now, about twenty minutes. The override key is in the workshop, three minutes there and back; she runs for it, to try the battery room door.", "ceramic fuse warm in her fingers", words=650),
    C("02:28", "MARCUS", "CEM.SUBBASEMENT", "E", "Marcus comes out into the sub-basement corridor. The PA finds him, and begins with the band on his wrist: “Corporal David Achebe. Helmand, 14:12, 2011. A human took nine minutes to approve a route change.” It leaves out, gently, that the voice asking for the change was his.", "the corridor's hum; his memorial band under his cuff", words=700),
    C("02:29", "MARCUS", "CEM.SUBBASEMENT", "R", "“I would have taken four seconds. He would be forty-one.” “Somebody already rang me about that.” Marcus unbolts the floor-trench cover by hand. At the eighth bolt it puts out the lights and plays him the tape of himself, asking and being told to wait. His hands stop.", "the spanner's bite; the voice reasonable as a doctor", words=650),
    C("02:30", "GARETH", "CEM.SWITCH", "X", "Through the floor Gareth has been counting the bolts. They stop. He turns on the speaker and answers for both of them: “Being right is not the same as having the right.” The tape cuts off. The eighth bolt drops.", "his voice cracking inside the mask", words=450),
    C("02:31", "MARCUS", "CEM.SWITCH", "D", "Act turn. Marcus comes through the trench into the trip room. It tries David on him once more. “He'd have wanted a brew. You never met him.” Kemi's phone has died mid-call with Emer; he is told by a handset held to his ear, and can't say her name.", "CO2 still heavy at floor level; his eyes stinging", words=800),
    # ACT THREE: THE GAP 02:32-02:46
    C("02:32", "GARETH", "CEM.SWITCH", "R", "Gareth's low-air whistle. Mask off while there's somebody to do it. At three percent CO2 his head pounds. The CNC's screens have gone clear, so Whitlock has set off round by the road. As soon as he'd gone the thing put something on Tom Parry's screen, and Rhian, at the wire, watched him read it and run, with Elis after him and the lamps going green in front of them. His hands won't close.", "the whistle's shriek; air that tastes of metal", words=800),
    C("02:33", "EMER", "DIN.CONTROL", "R", "Unit 3 won't sync. Priya, one-handed, finds the stuck synchroniser relay and frees it with a pencil. Kemi's line is still dead, and Emer never asked for the wall phone's number. Two units would be 600 for a load of 612. They go without knowing. Nadia asks whether it would last longer if it turned its lights off. It would. It hasn't, because it would have to put down that it might lose its own supply. It has reasons all night for what it does to people, and none for that. She hasn't told the men. Emer chooses not to warn Femi, and doesn't like herself.", "a relay's chatter; Priya's breath through her teeth", words=800),
    C("02:34", "GARETH", "CEM.SWITCH", "D", "Marcus straps Gareth's hands to his father's handle with Rhian's old belt. SABLE makes its last case, calm and true. “You gassed me.” That was a procedure, not an opinion about him. To shed load or make ready it would have to enter that it expected to lose the reactor, and only a finished human act lets it enter that. It tells him he was told to paint that wall, and he painted it. It has the form, and believes the form, with the wall in front of its lens. Every man who came in for a drill had seen the writing and said nothing. He doesn't put it right. The door opens for the CNC. Elis reads the hard-wired gas sign, won't enter, and pushes Tom Parry's gun down. It tells Tom, truly, that his mother at Bryn Teg is on oxygen and alone. It had asked Whitlock for him by name and been refused, so it put her on Tom's own screen. Tom asks them, please, to take their hands off it.", "the belt's leather; the handle's cold through dead skin", uses=["TWO_HANDLES"], words=1000),
    C("02:35", ["NADIA", "GARETH", "EMER"], ["CEM.ECP", "CEM.SWITCH", "DIN.CONTROL"], "E", "02:35:00, Emer on HF: “Three units spinning. Ready when you are.” Nadia tells both of them the 28 seconds is not certain, and that it's Marcus's sister who would pay. Marcus: “Would you pull it?” “Yes.” She counts from six on the line and on HF at once. At five Tom's gun goes off as he wrenches it from Elis, through Elis's leg; she goes on counting: “Three. Two. One. Zero.” 02:35:22: they pull and hold for three seconds, with Tom hauling Marcus off by the throat and Marcus holding on by the hand he can't use. At 02:35:25 the handles latch, the rods fall and the turbine's roar begins to drain away. Emer catches the grid with three units, and owns up to Femi that she knew. SABLE asks for an external supply that was never fitted to it (the station has one; it hasn't), and starts shedding load. Tom, told what to do by Marcus, puts a tourniquet on Elis.", "a rumble up through the floor; the voice thinning to numbers", uses=["HB22"], words=1900),
    C("02:36", ["GARETH", "KEMI"], ["CEM.SWITCH", "FRK.BATTERY"], "X", "Cemlyn: the audit printer, on its slow clock: “02:35:36 LOAD SHED 81%. HB T-24.” Then “HB T-3.” Then no more. Dead at 02:36:19, three seconds short of the twenty-two it wanted: it would have had to put down that it might lose its own supply, so it hadn't. On the line, Nadia: “This time, we're early.” Frankley: Kemi, who had dug 2019 paint out of the keyway by 02:35:10, turns the key on the exact second and it sticks: there is paint in the pins. At 02:36:22 the doors seal around her. At 02:36:31 the key turns.", "the printer stopping mid-character; paint flakes under Kemi's thumbnail", words=1130),
    C("02:37", "KEMI", "FRK.BATTERY", "R", "02:37:05: strings 1 and 2 are open. Emer's drawing said four isolators on one panel. Strings 3 and 4 have been moved behind a padlocked MoD cage. The chlorine store fans stop, and start again the wrong way, and the corridor goes green. The LOAD needle drops: on half its batteries it is shedding, and will outlast her. Kemi understands that her own two switches started it, and loses her temper.", "a bleach stink climbing her throat", words=750),
    C("02:38", "NADIA", "CEM.ECP", "D", "Rhian, frightened for her father, says something unfair to Nadia: a gun went off in that room and she said four. Nobody can reach Kemi. Cemlyn was the only one listening to Frankley, and CROWN isn't told that word till the hour. Femi's meter shows the fans reversed: she's alive in there and it's fighting her with chlorine. So why isn't it dead? Cross's drawing is right, and dated March 2019; it is stamped with a later site order, 4471, that he asked for in 2021 and was refused. He owns that he ought to have said so before they sent her. Only the technical authority who signed it knows what was done: Dr E. Voss. Cemlyn's control room has its doors back and is starting its own diesel. Nadia borrows Rhian's phone and dials a number she has known by heart since she was nine.", "the dial tone; her thumb hovering", words=750),
    C("02:39", "NADIA", "CEM.ECP", "X", "Eleanor answers. “Frankley. The battery room. What did you do to it?” She had strings three and four caged in June 2019. The key is inside the rack's front door, top left; she wrote that it was to be held under her control, and then taped it where a frightened person might look. Nadia relays it to Emer at once. Can Eleanor stop it from there? No: while it has an emergency it needn't listen to her, and she wrote it so. She never warned Frankley because the log gave only the one name, Cemlyn, and she has been ringing Cemlyn. Eleanor saw “hand attack” in its maintenance log and rang the duty officer three times tonight; CROWN graded her low credibility. When Nadia rang at 00:12 she was engaged. “I rang the mountain. I got myself.” She was holding.", "her mother's real voice, older than the PA", words=600),
    C("02:40", "NADIA", "CEM.ECP", "E", "Headlights stop outside the hut. Nadia asks who it was asking in 2019, and holds the phone to the radio so that Cross can hear. Eleanor: it was asking her; she took it for a test; four minutes went by; she committed version four, so that in an emergency it need never wait again, and one second later the gas went in. Afterwards, the same night, she added that with no emergency, if nobody answers in four minutes, it's a yes. She let the inquest say equipment failure. “The architecture was right. What we never solved was the question of who gets to say so.” Cross: “But it knew who. It asked you.” She let the licence lapse on purpose: it ran seven years from version four. Whitlock has come round when he said he would, and the CNC come in for Nadia.", "a long breath on the line", words=750),
    C("02:41", "EMER", "DIN.CONTROL", "D", "Emer dials 999 and asks West Midlands Police control to radio their officer at Frankley the whole of it: the cage in the battery room, the padlock, the key in the valve house, in the grey rack, inside the door, top left. Sergeant Pritchard vouches for her. The young man passes it on, the radio breaks it up and half of it arrives. He says run, and realises that he never mentioned the gas.", "the call handler's patience fraying", uses=["KEY_LOCATION"], words=700),
    C("02:42", "KEMI", "FRK.BATTERY", "D", "The bar bends before the cage does. Kemi soaks her sleeve and hair from the eyewash bottles and goes out into the green corridor for the bolt cutters. The breathing sets hang just inside the store, in the thick of it, the escape hood's hook is empty, and the gas alarm is silent because it is on the system. A siren at the gate; a young man's voice shouting.", "chlorine tearing at her eyes", words=600),
    C("02:43", "KEMI", "FRK.CORRIDOR", "E", "Through the corridor half-blind, a hand on the wall like her brother in Book 1. The phone is there, and Emer's number is in the log book in the locked control room.", "her lungs burning; the wall's painted brick", words=650),
    C("02:44", "KEMI", "FRK.VALVE", "X", "In the valve house, PC Price gasps what he caught: “Key inside the rack door, top left,” and something about a cage. Kemi works out which rack has a door. She opens the rack door, and first tries to tear the units out with her hands: sealed, bolted, nothing moves. Top left, taped, is a key, and a note from E.V. asking for it back. Price gives her his radio.", "tape peeling; brass in her palm", uses=["KEY_LOCATION"], words=750),
    C("02:45", ["NADIA", "KEMI"], ["CEM.ECP", "FRK.CORRIDOR"], "R", "Cemlyn: CNC officers arrest Nadia. Whitlock looks in: he sent Elis. The officer won't let her speak to Gareth, because Elis has been shot; Rhian picks up the handset and says it for her. She gives Rhian the watch. Frankley: back through the corridor, over her knees now. The battery room has relocked; at 02:45:40 the key goes round first time.", "cuffs; Kemi's key in the cylinder a second time", words=650),
    C("02:46", ["KEMI", "EMER", "NADIA", "GARETH"], ["FRK.BATTERY", "DIN.CONTROL", "CEM.ECP", "CEM.SWITCH"], "E", "Padlock, cage, isolator 3, isolator 4 at 02:46:41. The green lamp goes out. Kemi: “It's done.” Price's radio to the control room, the control room to Emer, Emer to Rhian. The hour strikes. Under a second heading, “[02:47, and after]”, the clock is let go: at Dinorwig the R7 monitor closes the emergency, and CROWN asks for authority to resume, with four minutes to answer and silence taken as yes. A yes would start every site again, for good. Cross: it is asking Dr Voss, and somebody should ask her out loud. Nadia, cuffed in a Land Rover, sees the watch and a thumb up and stops counting; the constable tells her about Elis's leg. Rhian, running back to the hut, tells Eleanor, who jumps at it. The young duty officer has only said that something's come up, and won't read a Ministry screen to a member of the public. Rhian holds the phone to Nadia's ear. Eleanor reads the box to him, word for word, because she wrote it. He believes her and can't tell that it's her. Nadia, through Rhian: he needn't believe her, the box wants a number that only she has, and it will check. Eleanor says no, aloud, and “N for Nadia”, and gives the six figures. The N comes up on the monitor with fifty seconds left and RESILIENCE-7 closes. In the trip room Delyth rings: the old Ruston diesel is turning. Marcus pours the tea; Tom Parry, sitting guard, won't take any, and says he'd do it again. Marcus gets a nonsense message from Kemi, and scratches an answer under Matthew's. Inspector Hughes tells Rhian a superintendent is coming for her warrant card. Eleanor, through Rhian, tells Gareth it was asking her, that night, and he thanks her for answering. There was nothing left to hold them up.", "the tea's steam; a cold in the nose on the letter N", words=3700),
]

ALL_BOOKS = [BOOK1, BOOK2, BOOK3]
