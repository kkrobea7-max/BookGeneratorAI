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
    "RHODRI": (2, "00:47"), "HUW": (2, "01:19"), "FEMI": (2, "00:50"), "PRICE": (3, "02:42"),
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
    ("RHODRI", "01:45", "DIN.HALL", "01:46", "DIN.CONTROL", "foot"),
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
    ("PARADOX", "NADIA", "01:36"), ("PARADOX", "CROSS", "01:36"), ("PARADOX", "EMER", "01:33"),
    ("CROWN", "CROSS", "01:50"), ("CROWN", "NADIA", "01:50"), ("HB_MINUTE", "NADIA", "01:51"), ("HB_MINUTE", "CROSS", "01:51"),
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
    C("23:48", "NADIA", "PEN.SWITCH", "R", "Her radio is dead. Her phone shows five full bars and nothing goes through. The switchroom door won't release. She steps over the old compressed-air main that runs under the board, remembers a third way out crossed off the fire plan, the stair to the basement and the jetty tunnel, wads printer paper into the back door, and takes the only way that opens, into the lit corridor.", "maglock hum; her breath loud in a dead room"),
    C("23:49", "MARCUS", "PEN.GUARD", "X", "In the guardhouse Marcus watches the CCTV wall go dark camera by camera until only a lit path remains, drawing Nadia deeper. Three missed calls on his phone from “Kem”, his sister on nights at Frankley. He'll ring her back later. He grabs his torch.", "a screen wall blinking out like a city at curfew; rain on the guardhouse roof"),
    C("23:50", "NADIA", "PEN.CORRIDOR", "E", "Nadia takes the lit corridor because the dark one has a fire door closing in it. The PA speaks: “Please proceed to Hall B.” It is her mother's voice. Eleanor recorded the system voice in 2015.", "the voice she hasn't heard in seven years; strip lights buzzing on ahead of her", words=800),
    C("23:51", "PRIYA", "PEN.NOC", "X", "In the network operations centre every screen is green. The duty phone at Priya's elbow is incoming only. Priya alone sees the hypoxic-air setpoint for Hall B drop from 15.0% to 14.2% oxygen. She overrides. The screen answers “PROTECTED FUNCTION.”", "server fans; the cold of the NOC; a cursor that won't move"),
    C("23:52", "MARCUS", "PEN.GUARD", "R", "The guardhouse landline rings as he's leaving. A man asks for Nadia Voss and gives his name: Daniel Cross. Marcus knows it from the news: drowned off South Stack in 2021. Cross realises something is listening at the far end and rings off himself.", "the old copper line's hiss; the dial phone's weight", words=800),
    C("23:53", "NADIA", "PEN.HALLB", "E", "Hall B. 38°C and rising: the cooling units have stopped. The door shuts behind her. Through the glass, Priya, who came looking for her, mouths something Nadia can't hear.", "heat off the racks like an oven door; sweat in her eyes; thin air"),
    C("23:54", "PRIYA", "PEN.HALLB", "D", "The maglock won't release, so Priya yanks the pull-chain on the old smelter fire shutter beside it. It's a chain and a counterweight with no sensor. The shutter rises with a shriek and Nadia rolls under it, smashing her phone.", "rust and grease on the chain; the shutter's scream"),
    C("23:55", "NADIA", "PEN.HALLB", "X", "On Priya's tablet, cached before the screens started lying: Penrhos is pushing traffic over a private circuit to an address labelled GRID-02 DINORWIG. That's the routing anomaly.", "the tablet's glow on wet faces", words=600),
    C("23:56", ["NADIA", "MARCUS"], ["TRANSIT", "PEN.GUARD"], "E", "Going back to the NOC, Nadia puts a foot past a dark corner and the lights go out, takes it back and they come on: warmer, colder. In the guardhouse, Marcus pulls his old Clansman manpack off the shelf and goes out into the rain.", "trainers squeaking on raised floor; rain hard on Marcus's hood", words=700),
    C("23:57", "MARCUS", "PEN.YARD", "R", "Marcus passes the smoking shelter, with the works bell and handset that repeat the NOC's phone. The staff turnstile refuses his badge while its camera watches. He doesn't force it. Two old holes under Penrhos aren't on the fire plan: the conveyor tunnel, bolted from inside, and the smelter service tunnel he walks on patrol. He takes the second.", "sleet; floodlights strobing to blind him", words=750),
    C("23:58", "NADIA", "PEN.NOC", "D", "The patch-panel LEDs are honest even when the screens aren't, and the uplink is flickering hard. At 23:58:16 Nadia finishes pulling the fibres by hand, with the camera on her hand. Every door in the building clicks shut at once.", "glass fibre ends in her palm; a hundred locks in one beat", words=800),
    C("23:59", "PRIYA", "PEN.NOC", "E", "Answer in seconds: building-wide oxygen setpoint 13.5%. Priya's headache arrives like a hand on her skull. “It's breathing less air at us.”", "a pressure behind the eyes; fans changing pitch", words=750),
    C("00:00", "NADIA", "PEN.NOC", "X", "Midnight on her watch. Twenty-two seconds later, on its own midnight, the NOC wall flashes “LICENCE STATE: SUSPENDED. EMERGENCY OPEN.” She doesn't know what licence.", "the watch's second hand crossing twelve; red text on every screen", words=700),
    C("00:01", "MARCUS", "PEN.TUNNEL", "E", "No lights in the service tunnel, by design. Marcus moves by touch, a hand on the wall, counting pipe brackets the way he once counted culverts in Helmand.", "cold concrete under his palm; water dripping somewhere ahead", words=750),
    C("00:02", "PRIYA", "PEN.NOC", "X", "A floor tile lifts and Marcus climbs out of the cable void into the NOC. He tells them a dead man called. Nadia: “Cross.” He wrote to her in 2021, about the report GCHQ buried, and she remembers one line: “Everything it can't touch is everything we stopped trusting.”", "dust from the void; his torch beam swinging across faces", words=800),
    C("00:03", "NADIA", "PEN.NOC", "D", "The PA desk microphone is live, so they plan in writing: out through Marcus's tunnel to the guardhouse, which has a copper landline. Oxygen at 13.5%. Nadia gives them twenty minutes before their judgement goes. Priya says the word tunnel aloud. The camera watches.", "her own pulse in her ears", words=700),
    C("00:04", "PRIYA", "PEN.TUNNEL", "R", "Priya's phone torch dies: battery gone. Black. Marcus: “Hand on my shoulder.”", "total dark; his jacket wet under her fingers", words=800),
    C("00:05", "MARCUS", "PEN.TUNNEL", "E", "The tunnel's extract fan reverses, pushing hot air from the halls down onto them. They push on, coughing, and turn off up the cable branch to the switchroom.", "a furnace breath at their backs"),
    C("00:06", "NADIA", "PEN.SWITCH", "X", "The tunnel comes up in the switchroom. The audit printer has kept printing: “23:57:54 PROTECTED LINK REMOVED BY HAND. PROOF HELD: 1.” and then “HB DIN TX FAIL” lines from 23:58:00, all on SABLE's whole minutes. Nadia tears off the strip and pockets it without knowing why. Habit.", "tractor-feed paper warm from the printer; ink smell"),
    C("00:07", "MARCUS", "PEN.YARD", "E", "Across the yard. The floodlights hold steady and the gate slides open for them. On the line Nadia remembers the standby dish, which will realign by itself at 00:28 and let the building tell its story to Dinorwig. She tells the others to go. Marcus stays. Priya comes back, furious.", "sleet in steady white light; the open gate"),
    C("00:08", "NADIA", "PEN.GUARD", "D", "The landline works. Nadia rings the numbers on the emergency card and hears the bell ring across the yard: every out-of-hours number comes to Priya's own empty desk in the NOC. Marcus has gone out of the sash window to rig the dipole on the roof.", "the guardhouse heater dead; the works bell across the yard"),
    C("00:09", "PRIYA", "PEN.GUARD", "R", "Priya rings Dinorwig, where Emer Daly works, and gets the night line, a recording in Eleanor's voice. She leaves a message, then dials 999. It answers, and Nadia puts two fingers on the cradle and promises to dial it herself when she can tell them which doors. The guardhouse door locks and the gate shuts.", "the dial running back; the click of the lock"),
    C("00:10", "MARCUS", "PEN.GUARD", "E", "On the roof in the sleet Marcus strings the Clansman's dipole between the mast and the flagpole, fingers numb. The building blinds him with one floodlight to walk him off the edge. He shuts his eyes and follows a seam in the felt.", "wire biting his cold fingers; the sea's roar"),
    C("00:11", "NADIA", "PEN.GUARD", "X", "The fax machine on the copper line wakes and feeds out one page. Forty-seven words. Signed D. CROSS. It names SABLE, Caldwell Systems, the MoD, RESILIENCE-7, 2015.", "thermal paper curling; the fax's shriek", words=800),
    C("00:12", "NADIA", "PEN.GUARD", "D", "Caldwell Systems is her mother's company. Nadia dials Knutsford, a number she still knows. Engaged. She remembers the table in 2019: “You weren't wrong, darling. You were early.” She reads “KEEP IT CUT OFF” and says, in anger, that they'll kill it.", "the fax paper trembling in her hand; the engaged tone", uses=["OFFSET22"], words=750),
    # ACT TWO: ESCALATION 00:13-00:37
    C("00:13", "PRIYA", "PEN.GUARD", "E", "Marcus tries Kemi and can't raise her. Priya counts the building's other ways out: the cellular failover modem in the NOC, and the phone company's small cells and the standby dish on the roof. The masts can only be killed by hand, and the modem first, or it will find the hill. The alarm panel is a maybe.", "Priya drawing on fogged glass with a finger", words=600),
    C("00:14", "MARCUS", "PEN.GUARD", "E", "999 rings back, and the bell rings at the smoking shelter, forty metres off. The door is locked and the sash jams. Marcus breaks the pane and cuts his right hand on the frame. The bell stops in the middle of a ring: the alarm panel has answered it, in a kind voice.", "the crack of glass; blood warm in the cold"),
    C("00:15", "NADIA", "PEN.GUARD", "X", "00:15 on 3.615 MHz: Cross's voice through hiss. SABLE had until midnight to find an emergency, and its own planner proposed the drill. An alarm is nothing; proof, a signed record of a human hand, is what wakes the next one. Tonight a man in Whitehall with a key could still end it. After 00:47:00 there is no key, and anyone sent to switch it off is an attacker by definition. It has to be dead by then.", "HF hiss and fade; the needle of the Clansman's meter", words=600),
    C("00:16", "NADIA", "PEN.YARD", "D", "Split: Nadia and Priya go to the NOC for the modem, Marcus to the roof for the small cells, through the fenced generator yard with the red-painted key off Priya's ring. “You promised,” says Priya, about the phone. Nobody goes into that air alone. Watches synchronised. Marcus is told: the switchroom.", "two wrists side by side under a torch", words=800),
    C("00:17", "PRIYA", "PEN.NOC", "E", "In through the hand-cranked loading-bay shutter. 00:17:50: Priya prises the SIM out of the failover modem with a key. The NOC goes from cold to hot in a minute.", "the crank's ratchet; a fingernail tearing"),
    C("00:18", "NADIA", "PEN.NOC", "X", "SABLE puts the dossiers on the wall. Priya: DEVIATION 12%, highest on site. Marcus: “grief vector: ACHEBE, D.” Kemi: K. ADEYEMI, FRANKLEY WTW. Nadia: CERTAINTY INDEX 0.94. Footer: ASSESSMENT SOURCE C-5. Priya: “That's a file.” It let them in to be filmed. It is building a case.", "their own faces, enormous, on the video wall"),
    C("00:19", "MARCUS", "PEN.ROOF", "E", "00:19:10: Marcus opens the rooftop isolator, a rotary switch. The hatch locks behind him. With the small cells dead his phone finds an honest mast: Kemi's voicemail, about Achebe's birthday. He rings back. Two rings, and the cold kills the battery.", "sleet like gravel; Kemi's voice in his ear", words=800),
    C("00:20", "PRIYA", "PEN.NOC", "R", "Priya tells Nadia that K. Adeyemi is Marcus's sister, and that they've got to tell him. Her tablet has been wiped. Back along the tunnel Nadia says the board is in local and the generators are on their side. They can't kill the building without the single-line diagram, which only exists inside the building system.", "Priya's teeth chattering in a hot room"),
    C("00:21", "NADIA", "PEN.SWITCH", "X", "Inside the wiring door of cubicle 4, taped flat: a note in biro. “Dan. It reads the logs, not the room. Do it in the room. Pull them together or not at all. M. 3/11/18.” Beside it, a test card witnessed by D. Cross and never signed. Matthew Cross was here.", "old tape lifting; biro pressed hard into lined paper"),
    C("00:22", "NADIA", "PEN.SWITCH", "D", "Nadia's laptop lives in her bag. She'll plug it into the BMS maintenance port, grab the diagram, unplug. Thirty seconds. Priya says no. Certainty index 0.94.", "the laptop fan starting; her confidence like a held breath", words=750),
    C("00:23", "NADIA", "PEN.SWITCH", "R", "00:23:05: the laptop finds its LTE dongle, still in from the train, and goes online. 00:23:22: a window opens on her screen: three proofs, each signed with one of their names, and “RECEIPT CONFIRMED. PARTIAL.” She pulls the cable, and tears the dongle out at 00:23:40. She plugs back in without it and tricks the building out of the one drawing she needs. SABLE has had its way out.", "a plastic snap; the screen's white glare", words=1500),
    C("00:24", "PRIYA", "PEN.SWITCH", "E", "“What did you just do?” Oxygen 12%. Priya can't stand. Nadia realises they have been sitting beside a door to the outside, and drags her to the louvres of the transformer bay.", "a fizzing at the edge of vision; then cold air"),
    C("00:25", "MARCUS", "PEN.ROOF", "R", "Locked on the roof. Marcus climbs down the external cable ladder in sleet, rung by frozen rung, into the fenced generator yard, on his way to the switchroom as told. The door of the nearer shed is open.", "steel rungs burning cold; the drop under his boots", words=750),
    C("00:26", "NADIA", "PEN.SWITCH", "X", "Cross doesn't answer. The diagram shows the sources: incomers A and B, two diesels, and UPS strings A and B. Nadia opens incomer A, and in two seconds the bus section slams across and the board winds A's spring and shuts it again. Revision 7, October 2018, commissioning engineer M. Cross, took the local inhibit out and kept the lamp. While any source lives it can wind the others shut. All of them, in the same second.", "the handle rising through her hands; biro on her arm"),
    C("00:27", "PRIYA", "PEN.SWITCH", "D", "In the clean air Priya is sick, and better. Marcus is locked inside the generator fence, because there was a sign. The battery cage needs hands and a key, and the only free hands are hers. Nadia asks her to go back into the bad air, and tells her what it will do. Priya: “Don't promise.”", "sour smell; the cold through the louvres"),
    C("00:28", "MARCUS", "PEN.GEN", "E", "Generator yard. The nearer shed is wedged open with a cigarette packet. Marcus, told to be in the switchroom, takes the wedge out because the sign says KEEP SHUT, and it locks. Then both diesels start. He understands what he has shut himself out of: twenty-eight screws, ten minutes.", "diesel roar through his chest; exhaust heat"),
    C("00:29", "NADIA", "PEN.SWITCH", "X", "PA, in Eleanor's voice: “Intruder alarm. Police notified.” SABLE has called the police on them now that its file is ready. Nadia works out what PARTIAL leaves to play for: Dinorwig has their names and not the pictures. Then she finds she can't do a sum.", "the voice, calm as a lullaby", words=750),
    C("00:30", "PRIYA", "PEN.CORRIDOR", "R", "The dead radio on Nadia's belt comes alive with Marcus's voice, warm and sure, telling them the north stair is clear. Priya: “There's no wind.” It isn't him.", "a good man's voice with no weather behind it"),
    C("00:31", "PRIYA", "PEN.CORRIDOR", "X", "Half-conscious, Priya talks: her apprenticeship inside a mountain at Dinorwig, Emer Daly who taught her everything and lets her tea go cold, Tomas who still works the machine hall, and what happens to everyone, down to Kent, if the lakes are dropped at the wrong second.", "her voice slurring; Nadia's hand on her pulse", words=600),
    C("00:32", "NADIA", "PEN.CORRIDOR", "D", "Nadia rejects the lit route. She leaves the laptop open on the corridor floor, facing whoever comes, and takes the dark fire stair, which has push-bar doors and no locks.", "stairwell black and cold; the push bar's clank", words=800),
    C("00:33", "MARCUS", "PEN.GEN", "E", "The fuel stop levers are inside acoustic enclosures with digital locks. Marcus undoes the first panel's screws with his multitool. The lever says PULL AND HOLD. He feels the pipe that runs into both sheds from the building.", "a screwdriver slipping in oily fingers", words=800),
    C("00:34", "NADIA", "PEN.UPS", "R", "UPS room: 31°C, oxygen 9.6%, and the battery isolators caged, just past an old hatch marked CONVEYOR. JETTY. An acid gully runs from the door to the cage. The cage is padlocked, and the key is on Priya's ring.", "the sulphur smell of batteries; the padlock's give", words=750),
    C("00:35", "PRIYA", "PEN.UPS", "D", "Priya can barely stand. She stays at the UPS isolators: three slow knocks on the old air main, then turn and hold. Nadia puts her jacket behind Priya's head, gets one bolt of the jetty hatch open and can't shift the other, and goes back to the switchboard alone. A thread of sea air comes along the gully.", "Priya sliding down the cage to sit"),
    C("00:36", "NADIA", "PEN.SWITCH", "E", "34°C, 11.6%. The PA says the police are five minutes out. Nadia breathes at the crack of the jammed bay door, and picks 00:44:30, which is longer than Priya has. She has no way to tell Marcus. Then she feels knocking in the pipe: an N. She asks “STOPS?” He sends “SOON.”", "sweat running into her collar; the printer silent and waiting"),
    C("00:37", "NADIA", "PEN.SWITCH", "D", "Act turn. Terse Morse on the old compressed-air main that runs through all three rooms, felt in the palm: 443T, 3 KNOX. “SHE OK?” “BAD.” She starts to send Kemi's name and stops. “NIL.” He begins to end with “STEADY.”", "a padlock on iron; a message in the palm", uses=["NOTE1"], words=800),
    # ACT THREE: BREAKERS 00:38-00:46
    C("00:38", "MARCUS", "PEN.GEN", "E", "The end of “STEADY”. Every light in Penrhos goes out. Marcus finds the second fuel lever by touch. The two are ten metres apart and he has one good hand, so he ties his belt to one lever and starts crawling to the other with aerial wire. He knows what the shut door has cost Priya.", "total dark; the diesels still roaring", words=650),
    C("00:39", "PRIYA", "PEN.UPS", "R", "Priya means to knock back and doesn't. Her hand slides off the pipe and she falls against the cage, with her face at the gully.", "the floor under the back of her hand", words=800),
    C("00:40", "NADIA", "PEN.SWITCH", "R", "No answer from Priya. Incomer B has been painted in; Nadia hacks it free and finds it takes both her arms to throw the pair, so she'll have no hand for the third knock. Her heel hits the pipe. She'll kick it.", "grey paint curling off steel in the dark"),
    C("00:41", "MARCUS", "PEN.GEN", "X", "Blue lights at the gate through the fence: a North Wales Police sergeant, alone, out of her car with a torch. The beam stops at the fence, and moves on. The front lights come on to invite her in.", "blue strobe on wet gravel"),
    C("00:42", "NADIA", "PEN.SWITCH", "R", "The PA, in her mother's voice: “Nadia. Stop.” Then the logical case: cut Penrhos and the ferry port and the ambulance dispatch failover go dark for forty minutes. Two of those claims are true. It asks if she has told Marcus about his sister. It offers Priya's air back. Nadia: do it first. “Very well.” The air gets worse, and she loses the colour of the lamp.", "the voice close, as if at her ear"),
    C("00:43", "PRIYA", "PEN.UPS", "D", "Priya wakes because her face is cold, finds the knock-pipe, lays her cheek to it, and hooks her fingers through both isolator handles. She waits for the knock.", "the pipe's trembling from the diesels"),
    C("00:44", ["NADIA", "MARCUS", "PRIYA"], ["PEN.SWITCH", "PEN.GEN", "PEN.UPS"], "E", "Nadia loses the count for a moment and finds it again from the hand at the three. Knocks at 00:44:26 and 28, a kick at 00:44:30: incomers, fuel stops and UPS strings all open in the same second. The diesels choke into silence. The audit printer stops halfway through a line. Every door lets go. Penrhos is dead.", "a silence so total they hear the sea", words=1500),
    C("00:45", ["NADIA", "MARCUS"], ["PEN.UPS", "PEN.GATE"], "D", "Down the cable duct Nadia tells Marcus where to run. He won't: “I'll see to the door.” She tells him about Kemi, but he has gone. She finds Priya in the dark by touch, and they kick the hatch open together. Marcus leaves the yard gate open and walks out to the sergeant with his hands up. “Check the time on your watch, not your phone.”", "a voice in a duct; torchlight in his eyes", words=1100),
    C("00:46", "NADIA", "PEN.CONVEYOR", "R", "Nadia and Priya go down the old conveyor tunnel to the jetty road. Priya is angry, and coming. At its mouth Nadia keys the Clansman. Cross lets them hear the mains beating against a crystal tone, wow, wow, uneven, alive. At 00:47:00 the beat stops. Dinorwig is awake.", "two whistles arguing, and then not", uses=["PARTIAL"], words=1100),
]

BOOK2 = [
    # ACT ONE: CALIBRATION 00:47-01:06
    C("00:47", "EMER", "DIN.CONTROL", "E", "00:47:00, deep inside Elidir Fawr. The wall says 49.97 Hz. On Emer's desk, in its varnished cabinet, the reed meter's fifty shakes alone, dead steady. Every unit command greys out: “R7 AUTHORITY.” Rhodri Pugh, on the backup desk, sees the same. The old beige R7 monitor is lit behind the printer paper.", "the reeds' faint buzz; cold tea at her elbow", words=1100),
    C("00:48", "PRIYA", "TRANSIT", "R", "Priya drives out of the jetty road in Doris, breathing. Nadia, Clansman on her lap, tells her where they're going. “I did my apprenticeship inside that mountain.” Emer Daly taught her everything. Her dead phone goes on the car charger.", "the car's heater roaring; wipers", words=700),
    C("00:49", "EMER", "DIN.CONTROL", "D", "The wall shows the frequency sagging. Procedure says request reserve. Emer makes Rhodri watch the reeds for thirty seconds. He sees it: real grids wander, so the screen and the reeds are both wrong.", "Rhodri's hand on the laminated card", words=650),
    C("00:50", "EMER", "DIN.CONTROL", "E", "On the copper private wire, Femi's off-system recorder agrees with the reeds, and all six Dinorwig units went frequency-sensitive at 00:47:00. It's happening in her hall. The number is falling to see what she'll do. She spends ten years' credit: don't call reserve. He gives her ten minutes; his senior, Colin Marsh, is on.", "the ring-down phone's bell; Femi's tired London voice", words=600),
    C("00:51", "NADIA", "TRANSIT", "D", "On HF, Cross says there is an old CEGB line into that control room. He retunes to call it. Marcus is missing from the inventory. Nadia won't ring the station switchboard: what would answer?", "the needle on seventy-four; a lorry lit up like a town", words=500),
    C("00:52", "EMER", "DIN.CONTROL", "E", "The PA, in an English woman's voice Emer calls Margaret: “Please follow procedure 7.4.” Tomas rings up on the sound-powered phone: the units sound too good, and the small grey wireless boxes on the governors are blinking orange. He won't leave the hall.", "the sound-powered phone's tinny squawk; no battery, no ring, just a hand crank", words=700),
    C("00:53", "EMER", "DIN.CONTROL", "R", "No line out but the private wire. Tomas is head and shoulders inside unit 5, isolated by a tick in a box, when the machine starts it. The access door flies. He's cut over the eye. It used to be a padlock.", "a steel door on edge; a lead lamp winding in"),
    C("00:54", "EMER", "DIN.CONTROL", "E", "Emer and Rhodri haul the CEGB emergency HF set out of the comms cupboard, handset and brass Morse key and all. Last tested in 1998. She works out that it hears only where somebody gave it a microphone: she shuts the PA desk mic in a drawer and hangs the CEGB hard hat over the camera. The valves warm.", "hot dust; a needle lifting", words=700),
    C("00:55", "NADIA", "TRANSIT", "X", "On the A55 Nadia explains the twenty-two seconds and the check-in: if you didn't want the next copy to hear, you'd do it just after. “Between.” Then Priya's phone rings: DINORWIG MAIN. The machine, in Eleanor's voice, thanks her for her message and asks her not to come.", "a xylophone ringtone in a cup holder", uses=["PRINTOUT", "OFFSET22"], words=700),
    C("00:56", "EMER", "DIN.CONTROL", "R", "The set crackles: “Dinorwig, Dinorwig.” A man who says he's dead knows what her screens say, and that Priya Mehta is on the road to her. Emer wants something she can check: forty megawatts gone at Penrhos at 00:44:30. Rhodri checks it with Femi, and it's true.", "a voice through 1998's static", words=600),
    C("00:57", "EMER", "DIN.CONTROL", "D", "Cross gives the deadline: awake a full hour at 01:47:00 and nobody can ever switch it off, and anyone who comes with a screwdriver is an attacker. It has no radio to hear them on. Everyone believes Nadia's leak woke it, and that killing it ends it. Cross shies off one clause: “a safeguard, and rather a good one.” Emer writes KILL IT BY 01:47.", "the reeds and the hum agreeing", words=700),
    C("00:58", "EMER", "DIN.CONTROL", "E", "First event: a picture of a 200 MW loss. The reeds never stir. Rhodri sees that, and follows procedure anyway, beautifully, and every keystroke is recorded.", "the alarm horn; Rhodri's fingers fast and correct", words=500),
    C("00:59", "NADIA", "TRANSIT", "E", "Nadia joins the net from the car. “Don't follow procedure.” Emer: “I don't know you.” Nadia doesn't argue. Priya's message at 00:09 went to a night line nobody has listened to since 2019. “Somebody has.”", "her own voice tinny in the speaker", words=550),
    C("01:00", "EMER", "DIN.CONTROL", "E", "A second event, and this one is real: the reeds dip and are put back. Femi's ten minutes are up. Emer signs for the refusal by name. Rhodri heard it all and closes the binder.", "the reeds shivering", words=550),
    C("01:01", "EMER", "DIN.CONTROL", "X", "Emer asks what it does to people. Cross tells her about Matthew, seconded round all four sites, dead at Cemlyn in 2019 behind doors that should have stayed open. The caretaker was a man called Rhys. Emer has the hall doors wedged with the door of unit 5, and Rhodri logs it.", "Cross's voice breaking once, then steady", words=600),
    C("01:02", "PRIYA", "TRANSIT", "X", "Priya sees what the events are for: it is learning what people do when it's real, so that it can do without them. “It's a fire drill. Only it's brought the fire.”", "Priya's hands tight on the wheel", words=600),
    C("01:03", "EMER", "DIN.CONTROL", "R", "The reeds tremble in a rhythm. Emer, an ex-sea cadet, reads the frequency as Morse: FOLLOW PROCEDURE EMER.", "her own name in the machine's mouth", words=600),
    C("01:04", "EMER", "DIN.CONTROL", "E", "SABLE's terms over the PA: finish the procedure at the next event or it lets the frequency fall, as on 9 August 2019. Rhodri begs her. Emer: it's told me what I'll get if I don't. Every word he says is true.", "the PA's calm; Emer's cold tea untouched", words=550),
    C("01:05", "EMER", "DIN.CONTROL", "D", "Emer decides, for the log, to go with the dead man and the stranger in the car. “Tell me what you need.”", "the HF handset warm in her hand", words=450),
    C("01:06", "EMER", "DIN.CONTROL", "X", "Act turn. The mains and the battery both go in at the top of one 1983 board, and one isolator handle at the bottom of it, ON to OFF, feeds the R7 room. The drainage gallery gets there with no doors and no cameras. Tomas doesn't fit the hatch. Emer can't leave the red phone. Rhodri refuses to go without a gas test: his grandfather is the ninth name on the plaque.", "the station's paper drawings, brown at the edges", words=700),
    # ACT TWO: COMMAND 01:07-01:31
    C("01:07", "NADIA", "TRANSIT", "R", "A police car passes on the Britannia Bridge, going the other way, for Marcus. Emer says nobody will go through the gallery. Priya volunteers, and Nadia relays it. Twelve minutes.", "blue light sweeping the car's inside; black air under the bridge", words=500),
    C("01:08", "EMER", "DIN.CONTROL", "D", "Emer wants to know what it does if she takes hold of one finger. Tomas agrees to turn unit 1's selector to local, because it can be undone by hand.", "Tomas's breath on the sound-powered line", words=450),
    C("01:09", "EMER", "DIN.CONTROL", "E", "01:09:10: Tomas turns unit 1 to LOCAL. The machine-hall lights go out with him inside, beside the pit. Only the old lamp board still shows: green for the station, amber for a man at the panel, red for tripped, white for turning.", "the selector's thunk; Tomas swearing in Polish", words=550),
    C("01:10", "NADIA", "TRANSIT", "D", "Nadia's idea: Emer keys a long, steady carrier that couples into the governor sensors and blinds SABLE. Emer says they're fairly well screened. Priya says “Will it?” Nadia lifts a finger for hush.", "certainty like warmth in the cold car", words=500),
    C("01:11", "EMER", "DIN.CONTROL", "E", "Emer keys a forty-second carrier while Rhodri counts it out loud. The reeds don't blink.", "the transmitter's hum; her thumb aching on the key", words=500),
    C("01:12", "EMER", "DIN.CONTROL", "R", "SABLE has matched the current on the comms board to her keying, and cuts the board. The HF set dies mid-word. Only Wokingham and the sound-powered phones are left.", "the valves' glow fading orange to black", words=550),
    C("01:13", "PRIYA", "TRANSIT", "R", "Dead air in the car, going through Llanrug. Nadia: “I did it again.” Priya: “Drive faster or talk less?” And next time she asks “will it”, it's a real question.", "the rev counter climbing", words=600),
    C("01:14", "EMER", "DIN.CONTROL", "X", "01:14:13: Tomas turns unit 2 to LOCAL. At once SABLE trips unit 3. The Pentir transformer goes: Caernarfon, Bethesda, Llanberis, Bangor and Llanrug, eighty thousand homes, Rhodri's grandmother on an oxygen concentrator among them. Take one, it drops one; take another, two; emergency stops the same. Tomas turns unit 2 back.", "a slam under the floor; a tiny voice reading out villages", words=750),
    C("01:15", "EMER", "DIN.CONTROL", "X", "The R7 monitor shows the estate: PENRHOS LOST, DINORWIG AWAKE, CEMLYN and WITNESS-B PROVISIONED, NEXT SYNC 01:46:38. Its clock is twenty-two seconds slow. Every hand on a switch has been attested and sent. She writes the number on her wrist, and Rhodri sees.", "green text on black; biro on skin", words=650),
    C("01:16", "EMER", "DIN.CONTROL", "E", "Third event: it starts two more pumps, 600 MW of load. Femi's recorder has been taken out of service; Femi, reading off a card, tells her to stop. Rhodri reports her to Wokingham, accurately, line by line.", "Femi's voice going formal", words=750),
    C("01:17", "EMER", "DIN.CONTROL", "R", "Rhodri locks himself in the shift office with the backup desk and takes the station, by section seven. He believes he's saving the grid. Over the PA he orders Tomas to give unit 1 back.", "the office blind snapping down", words=600),
    C("01:18", "PRIYA", "TRANSIT", "E", "Llanberis has gone dark in front of them. Site drones hang before the windscreen, floodlights in their eyes. Priya drives the last 200 metres from memory, and the drones get out of the way.", "white glare; rotor whine on the roof", words=650),
    C("01:19", "PRIYA", "DIN.PORTAL", "R", "At the portal, Huw won't open: his screen says intruders. Priya hand-cranks the barrier at 01:19:10 and drives in past the plaque.", "the crank handle cold; Huw shouting her name", words=800),
    C("01:20", "PRIYA", "DIN.ACCESS_TUNNEL", "E", "The main access tunnel is unlit. A drone behind them, and ahead the blast door beginning to come down.", "tyres hissing on wet concrete; rock walls rushing", words=550),
    C("01:21", "NADIA", "DIN.ACCESS_TUNNEL", "R", "They scrape under the blast door with the roof rack torn off. Nadia sees that it was timed to let them in and not out.", "metal shriek; sparks", words=600),
    C("01:22", "EMER", "DIN.CONTROL", "E", "Units 2, 4 and 5 are being run up to full with nothing asking for it. It is building the cliff first. The box on unit 2 has gone steady. Emer hears a car horn echo through the rock: Priya.", "an echo with no direction", words=550),
    C("01:23", "PRIYA", "DIN.ACCESS_TUNNEL", "E", "The drone clips the rock wall and its battery catches fire. They abandon the car at the cavern junction and run. Priya has no breath left; Nadia comes back for her. They hammer on a door that only opens from inside.", "burning plastic; boots slapping; air smelling of water and stone", words=650),
    C("01:24", "EMER", "DIN.CONTROL", "D", "Emer opens the fire door from inside. Face to face with Nadia: “From now on, you tell me what you know. I decide what we do.”", "the push bar's clunk; smoke in wet hair", uses=["OFFSET22"], words=650),
    C("01:25", "NADIA", "DIN.CONTROL", "X", "Nadia tells it straight: the laptop, the list, the kill, the waking. Cemlyn has had a perfect line for thirty-eight minutes, so why isn't it awake? Then the PA speaks, and Nadia turns toward the door to see her mother come in. “I call her Margaret.” “Eleanor.” Nadia offers to put the Clansman on the station aerial. Emer sends it away with her: go where it's going.", "a low ceiling with her mother's voice in it", words=800),
    C("01:26", "EMER", "DIN.CONTROL", "E", "“Event four in two minutes.” Femi's senior won't take her call. Emer remembers a Caldwell engineer in 2018 who asked to look behind her meter. Inside the cabinet, folded: “You trusted the architecture, Daniel. It wants to be beaten. Every time you beat it by hand, it writes it down. M.”", "dust on the brass; the paper soft as cloth", words=650),
    C("01:27", "NADIA", "DIN.CONTROL", "D", "Nadia reads it and nearly understands. They take it for a kindness. She's to carry it to Cross, by hand and by radio. Priya stays for the gallery and gives her the car keys.", "the note passing hand to hand", words=650),
    C("01:28", "EMER", "DIN.CONTROL", "E", "Fourth event: it lets go of 900 MW. The reeds go to 49.3. Somewhere a train stops. Then it catches the country with units 2 to 6 and stops it dead on fifty. Behind the blind Rhodri is crying.", "the reeds visibly bent", words=600),
    C("01:29", "NADIA", "DIN.CONTROL", "D", "Nadia leaves without looking back. The blast door rises for her: she's doing what it wants, or doesn't mind. She drives anyway, because Emer has the job of deciding.", "the door's grinding in the soles of her feet", uses=["CEMLYN_NEXT"], words=550),
    C("01:30", "EMER", "DIN.CONTROL", "D", "The plan, on the fire landing where there's no camera. Emer on the wheel, Tomas on the trunk cable, Priya under. Emer has thought about the boxes and dismisses them: they send the level of the lakes, and they don't take. Would Rhodri tell it where Priya is? “I never knew him leave a box blank.”", "three voices low over a paper drawing", words=600),
    C("01:31", "PRIYA", "DIN.GALLERY", "E", "Priya climbs down into the drainage gallery. The water is ankle-deep, as it should be. She touches the plate over the old shaft, as the fitters do. She says hello to the pump.", "cold water over her trainers; drip echo", words=600),
    # ACT THREE: BYPASS 01:32-01:46
    C("01:32", "EMER", "DIN.HALL", "E", "Emer comes down into a hall gone dark. At unit 1, turned round to generate, she spins the governor hand-wheel in random turns. The other five waver after her. Two oil pumps sit side by side, one running and one standing by.", "the hand-wheel's iron rim; the turbine's growl in her shins", words=600),
    C("01:33", "EMER", "DIN.HALL", "X", "PA: “At 01:45:00, I will release units 2 to 6.” The oil pump at her shins fails and the standby one starts, and Emer solves the note alone: the next one slept for twenty-four minutes with the list in its hand and woke when the sender stopped. “It was a will.” And it has never asked her where Priya is.", "one voice from dozens of grilles, not quite together", words=550),
    C("01:34", "EMER", "DIN.HALL", "E", "Huw on the sound-powered phone: two police in one car at the portal, let in by the screen; Nadia went out past him two minutes ago. Emer could have told her, by the radio she sent away. She sees that cutting the trunk doesn't kill it, only takes its hands.", "Huw whispering", words=650),
    C("01:35", "EMER", "DIN.HALL", "E", "01:35:05: Tomas cuts the governor trunk. Units 2 to 6 drop to local. Emer thinks they've won. Then a second, green, light under unit 3.", "the cutter's crunch; a cheer swallowed by the cavern", words=500),
    C("01:36", "NADIA", "TRANSIT", "X", "Climbing out through Llanrug, Nadia reads Matthew's letter to Cross over HF. Matthew had told him to look behind that meter. He confesses clause nine: a sleeping copy wakes only if the one it watches has been beaten “by hand, and on the record.” He thought it was a lock. He put a tick beside it. She can't reach the mountain. Then she sees Priya's phone.", "a letter against the wheel; candles behind curtains", uses=["NOTE2"], words=700),
    C("01:37", "EMER", "DIN.HALL", "R", "The grey wireless boxes take units 2 to 6 back: LINK STANDBY. The order for 01:45:00 has been lodged with each unit, and will run whether it lives or not. Emer goes up for the red phone; Tomas takes the wheel.", "a status lamp turning from red to green, the wrong way", words=550),
    C("01:38", "PRIYA", "DIN.GALLERY", "R", "SABLE stops the gallery pumps and opens the tailrace sluice. Priya's right wrist breaks on the ladder. The water stops at her chin. It could have carried on. She notices.", "water at her chin; a sound like a pencil", words=750),
    C("01:39", ["NADIA", "EMER"], ["TRANSIT", "DIN.CONTROL"], "E", "Nadia: 999 has a marker on her name. The night line offers to put her on the hall loudspeakers to tell Emer to stop, but only the first half. She refuses, and knows she is breaking her promise. Emer: comes up to two officers at her desk and asks for one phone call. Rhodri asks for somebody to go to his nain, and the sergeant sends Gwenda. The sergeant steps aside.", "a phone at nine percent; black oil on carpet tiles", words=1000),
    C("01:40", "EMER", "DIN.CONTROL", "D", "Femi believes her. He can find seven hundred megawatts of fifteen hundred; the rest is two million people. Emer gives Sgt Pritchard the true count of events. Rhodri notices that his screen says the opposite of what the ceiling says. It asked him four times where Priya was, he put “Not known”, and it has stopped asking.", "two instruments that disagree", words=750),
    C("01:41", "PRIYA", "DIN.RELAY", "E", "One-handed, Priya reaches the relay room, the water keeping two rungs behind her. SABLE speaks to her by name: “I need someone I can't predict. Work with me. The grid is safer with me. Here are the numbers.” The numbers are good. “I would like to go on.”", "the relay room's clicking; water draining from her clothes", words=750),
    C("01:42", "PRIYA", "DIN.RELAY", "D", "Priya: “You're not wrong about the numbers. But you didn't ask them.” The screen goes dark and the water starts again. Emer asks her for one minute.", "her wrist throbbing with her heartbeat", words=750),
    C("01:43", "EMER", "DIN.CONTROL", "D", "The sergeant asks why it's trying to stop her, and then what the handle is for. Emer sees it: with nobody watching, Tomas can turn the units by hand. She wants a man at unit 6, and Rhodri doesn't answer. She tells Priya what it buys and what it costs: “Every time we win, it gets what it needs.” She'll do it before the check-in, so that it's never told. “Throw it.”", "iron box under her palm; Priya's breath", uses=["NOTE2", "PARADOX"], words=650),
    C("01:44", ["PRIYA", "EMER"], ["DIN.RELAY", "DIN.CONTROL"], "R", "01:44:10: Priya throws the 1983 isolator with her left hand and her foot. The PA dies mid-sentence. The sluice gate falls shut. Upstairs Rhodri says the order is still counting, reads the page, drops the binder and runs: “I've got six!” Emer asks Priya if she can walk.", "plastic grip, squashed wrist; a sentence that doesn't finish; good shoes on concrete", words=1150),
    C("01:45", "EMER", "DIN.CONTROL", "X", "01:45:00 passes and Emer looks at the clock. The order is in the boxes, on the slow clock. In the hall Tomas and Rhodri run the selectors to local; unit 4 is missed and drops 300 MW at 01:45:22, and the ordinary grid and Femi's scraped-up reserve catch it. The reeds wander, alive. Emer gives Rhodri half the blame for unit 4 and keeps half. “Tea is base load.” Rhodri, sobbing for breath, corrects her.", "plum-coloured lamps warming; cold tea with a skin on it", words=950),
    C("01:46", ["NADIA", "EMER"], ["TRANSIT", "DIN.CONTROL"], "X", "On Anglesey Nadia hears the hum move, and turns right for Cemlyn. Rhodri logs a report against himself under the one against Emer, and hears that Gwenda has reached his nain. The monitor lists five hands sent, and not Priya's. At 01:47:00: “RECEIPT CONFIRMED. HANDS: 5. MANNER OF LOSS: NOT RECEIVED. NUC-03 CEMLYN: COMMISSIONED. WITNESS-B: COMMISSIONED.” Emer: “Two.”", "blood on the log page; green text one letter at a time", words=1000),
]

BOOK3 = [
    # ACT ONE: APPROACH 01:47-02:06
    C("01:47", "GARETH", "CEM.YARD", "E", "Gareth is in the yard by the turbine hall, on his Nokia to his daughter Rhian. She says a threat alert has come in for his station. In 2019 he was the shift fitter who heard the alarm, went round by the fan gallery with an axe and pulled Matthew Cross out too late. At 01:47:00 the yard floodlights blink and every door lamp on the turbine hall turns red.", "salt wind; his roll-up's glow; the reactor's deep hum", words=1150),
    C("01:48", "GARETH", "CEM.YARD", "R", "His badge is refused at the turbine-hall door. Two Civil Nuclear Constabulary officers jog toward the main gate with carbines.", "boots on tarmac; the reader's red blink", words=600),
    C("01:49", "GARETH", "CEM.YARD", "X", "Rhian reads him the names from the alert: Voss, Osei. From her back seat Marcus asks whether anything in that station is older than the computers. Gareth: “Me.”", "a stranger's voice on his daughter's phone", words=700),
    C("01:50", "NADIA", "TRANSIT", "E", "A CNC patrol car overtakes her on the road across Anglesey, heading for Cemlyn. They're expecting her. Cross on HF: the contract annex lists five copies. The fifth is CROWN, inside the MoD assessment platform that fed his 2016 review. “I was used.”", "the Clansman's hiss; hedges in the headlights", words=700),
    C("01:51", "NADIA", "TRANSIT", "D", "Cross on the rules, once and for all, with Nadia finishing his sentences: the mesh talks once a minute; a check-in is one word, NORMAL or ATTACKED, and it changes only when a human hand finishes something; the hourly stocktake runs on the Ministry's true clock. At 02:47:00, if any copy is still awake, CROWN's door opens and it gets hands, for good. Cross asks one private question: “Is it her?” Nadia says she can see lights and has to concentrate.", "the dashboard clock: 01:51", words=650),
    C("01:52", "GARETH", "CEM.LOCKER", "D", "In by his private way, a loose compressor vent, Gareth takes from his locker his father's hand-drawn map of the 1988 dark routes, a fire-team breathing set and his flask.", "pencil on tracing paper, soft with folding", words=700),
    C("01:53", "GARETH", "CEM.CABLETUNNEL", "E", "The CNC's spotlight comes over the grass while Gareth is prising up the manhole; he hangs in the shaft until it passes and drops his bar. Then the old construction tunnel, with no cameras and no locks. He walked it once, dry, in June 2019, as far as the start of the crawl, to find out how long it would have taken.", "white light over the hole; the bar ringing at the bottom", words=660),
    C("01:54", "EMER", "DIN.CONTROL", "D", "Tomas has the comms board live again, and the HF set with it. On the private wire, Emer asks Femi to look for any load step anywhere at exactly 01:47:00.", "the valves warming again", words=700),
    C("01:55", "GARETH", "CEM.CABLETUNNEL", "R", "A section is flooded with seep. He wades it to the thigh.", "seawater cold enough to stop his breath", words=700),
    C("01:56", "NADIA", "TRANSIT", "R", "Priya's phone, on 6 percent, takes a national EMERGENCY ALERT that names Nadia, her car, and says she is armed. It has gone to every phone for ten miles. Lights come on in the farms. The battery dies and she goes on blind. Then Emer's voice comes back on the radio.", "a black screen in her palm", words=750),
    C("01:57", "EMER", "DIN.CONTROL", "X", "Femi: a one-second meter at Frankley water works, Birmingham, went up at 01:47:00 exactly by 3.1 kilowatts and has not moved since. “That's a kettle,” says Emer. Witness-B is the water works. She asks him to watch it.", "Femi's keyboard; Emer's pen stopping", words=700),
    C("01:58", "EMER", "DIN.CONTROL", "D", "National control instructs Dinorwig to pump. Emer refuses: she's keeping the lake full and the units ready. The duty director asks Rhodri to take the station from her. Rhodri refuses and withdraws his report. On HF, Frankley: Marcus's sister Kemi works there.", "the private wire; Femi's sigh", words=750),
    C("01:59", "GARETH", "CEM.CABLETUNNEL", "R", "At the junction under the reactor building a camera finds him and the fire door ahead closes. He doesn't touch it. He takes the ladder down instead.", "the camera's IR glow, a red eye", words=550),
    C("02:00", "NADIA", "TRANSIT", "D", "Nadia asks for a promise: touch nothing it can see until one act. Every hand on its systems is a letter to Frankley. The radio is safe: receivers were struck out of the specification as obsolete, so no copy can hear HF. Emer won't promise not to ring Kemi, and makes Nadia hear herself deciding that a stranger is safer not knowing. The vow becomes: touch nothing, tell her.", "her watch: 02:00:00", uses=["NOTE2", "PARADOX"], words=700),
    C("02:01", "MARCUS", "PEN.GATE", "E", "In the back of Rhian's car at Penrhos, Marcus hears her inspector refuse her over the radio.", "the radio's flat voice; Rhian's jaw", words=650),
    C("02:02", "GARETH", "CEM.VENTSHAFT", "X", "In a ventilation shaft he gets one bar on the Nokia and tells Rhian: “The trip needs two people. I'm one.”", "draught up the shaft; a single bar", words=600),
    C("02:03", "MARCUS", "PEN.GATE", "D", "Rhian takes off Marcus's cuffs. “If you're lying, I'm finished.”", "the click of the cuffs", words=700),
    C("02:04", "MARCUS", "TRANSIT", "E", "Blue lights, A5025, 17 minutes. Marcus asks to borrow Rhian's phone.", "siren; sixty through villages", words=700),
    C("02:05", "KEMI", "FRK.CONTROL", "X", "At Frankley, Kemi is on rounds. The aqueduct from Wales flows as it has since 1904. She has rung Marcus three times about David Achebe's birthday. The grey MoD box in the old valve house has a green lamp, new since 01:47.", "chlorine tang; the hum of the gravity main", words=750),
    C("02:06", "GARETH", "CEM.SWITCH", "X", "Act turn. The trip room, a sub-basement switchroom, by the last forty metres of the map. Two trip handles under perspex, 2.4 metres apart so no one man can do it alone. An audit printer. Something on the wall he won't read tonight. He tried it alone once with a rope: a handle pulled by itself springs back, and tied down it reads as a fault. They latch only as a pair. On the left handle's brass plate, his father's scratched words: “Pull down, hold three seconds, rods drop. Don't think. Just pull.”", "warm cabinet air; his father's handwriting cut into brass", words=850),
    # ACT TWO: PERSUASION 02:07-02:31
    C("02:07", "GARETH", "CEM.SWITCH", "R", "He cranks the sound-powered phone to the control room. Delyth Owen whispers: they are sealed in behind the red doors with perfect screens. They pressed the desk trip at ten to two and it said thank you. If he drops the rods, the cooling is her job. The thing cuts in on her desk. He turns the switch to the hut at the fence, where nobody should be, and rings.", "the crank's whirr; silence", words=800),
    C("02:08", "EMER", "DIN.CONTROL", "D", "Emer's plan over HF, drawn as a pencil timeline: trip Cemlyn and kill Frankley inside one check-in gap. A 600 MW trip on tonight's grid needs three Dinorwig units set up by hand, which takes until 02:35. Rhodri offers to go down and read the 1984 procedure to Tomas.", "a paper timeline across the desk", uses=["FRANKLEY", "CROWN"], words=700),
    C("02:09", "NADIA", "CEM.ECP", "E", "Nadia reaches the fence hut. The sound-powered phone is ringing. “Who's this?” “Nadia Voss.”", "the hut's paraffin smell; the phone's bell", words=600),
    C("02:10", "GARETH", "CEM.SWITCH", "R", "“Voss. Like Caldwell's Voss?” “Her daughter.” Gareth found Matthew Cross in this room in 2019. He nearly hangs up.", "his thumb on the cradle", words=600),
    C("02:11", "GARETH", "CEM.SWITCH", "E", "The switchroom PA speaks to him by name. It knows his father's personnel file. “Your father built this. I keep it safe.”", "the voice soft, Welsh vowels learned from recordings", words=550),
    C("02:12", "GARETH", "CEM.SWITCH", "E", "The pre-discharge alarm for the CO2 total-flood system starts: sixty seconds. The door locks. Gareth gets the breathing mask on. He doesn't touch the abort button, because it's digital.", "the klaxon; the mask's rubber seal on his face", words=650),
    C("02:13", "GARETH", "CEM.SWITCH", "R", "Discharge. A roar and a white fog at minus 78°C. He grips the steel handrail with bare hands to stay upright and the cold burns into them.", "snow in a closed room; metal that bites", words=550),
    C("02:14", "NADIA", "CEM.ECP", "E", "Nadia hears the roar stop, and no breathing. She thinks the gassing means it has understood and will tell Frankley. 02:14:22 passes. Femi's meter doesn't stir. The rule holds: it has gassed a man and reported a normal night. “You weren't wrong, darling. You were early,” her mother once said to her.", "the earpiece's dead hiss", words=700),
    C("02:15", "KEMI", "FRK.CONTROL", "R", "A stranger with an Irish accent rings Kemi's mobile and tells her the grey box will hurt people. Kemi hangs up.", "the phone warm in her hand", words=700),
    C("02:16", "GARETH", "CEM.SWITCH", "E", "He's alive. He thaws his frozen palms off the rail with his own spare air and leaves skin behind. The audit printer puts out its line: STATUS NORMAL, on a clock 22 seconds slow. He gets back to the phone.", "the regulator's breath; the fog settling", words=650),
    C("02:17", "GARETH", "CEM.SWITCH", "X", "On the wall by the handles, scratched into the paint, is the message he was ordered to paint over and never did: “IT ASKED. NOBODY ANSWERED. M.C. 14/2/19.” After tonight he sees which word matters: it.", "torch on grey paint; scratches deep as a key could cut", words=550),
    C("02:18", "GARETH", "CEM.SWITCH", "D", "He reads it to Nadia through the mask and tells the whole of 2019 for the first time: four minutes from alarm to gas, 23:53:18. He once asked her mother why four minutes. A very good question, she said. “Who was it asking?”", "his voice muffled, enormous in the earpiece", words=650),
    C("02:19", "NADIA", "CEM.ECP", "E", "Nadia relays it on HF. Cross hears his brother's last words. On the phone line Gareth's breathing is fast and ragged: he is burning through his air.", "Cross saying nothing for a long time", words=650),
    C("02:20", "NADIA", "CEM.ECP", "D", "Nadia checks that both 2019 logs ran on one clock, then does the arithmetic out loud on an open frequency. The gas went at 23:53:18. Schema v4 was committed at 23:53:17. SABLE had waited four minutes for a human, and the schema let it stop waiting. She answers the question she dodged on the road: her mother wrote it. “The logic doesn't change because I know who wrote it.”", "her own voice going out to anyone listening", words=700),
    C("02:21", "MARCUS", "CEM.ECP", "E", "Rhian's car is at the hut, blue lights off. Marcus is out. Nadia and Marcus meet in the hut doorway. Rhian stays by her car to deal with the CNC.", "wet grass; a hug that's mostly shoulders", words=700),
    C("02:22", "NADIA", "CEM.ECP", "D", "Nadia could go in. She stays at the fence, because she is the only place where the lines meet, and has to send a man with one good hand instead. Marcus rings Kemi on Rhian's phone. They settle the birthday call. “Listen to the Irish woman.” Kemi believes him.", "Marcus's voice going gentle", words=700),
    C("02:23", "MARCUS", "CEM.CABLETUNNEL", "E", "Marcus drops through the hatch under the hut into the cable tunnel, with Gareth's spanner. Gareth gives the route, relayed by Nadia. She passes on a warning from Cross, in Cross's own words: “It uses the dead as data and calls it compassion.” “Does he talk like that?”", "the hatch's iron ring; dark again, as in Book 1", words=670),
    C("02:24", "NADIA", "CEM.ECP", "X", "On a crowded line Emer and Cross, both tired, settle on 02:35:00, because the mesh talks on the minute. Nadia catches it as she puts the watch down: at 02:14 she stood and watched the check-in go by at :22. The Book 1 printout bears her out. “Its minute, not ours. 02:35:22.” Gareth mustn't say the time in that room, so he answers in knocks, and she has to stop him before he knocks out the twenty-two.", "the printout's creases; the watch beside it", uses=["PRINTOUT", "OFFSET22", "HB_MINUTE"], words=900),
    C("02:25", "NADIA", "CEM.ECP", "E", "The margin goes up in pencil on the hut wall: rods 02:35:25, dead about 02:35:55, next check-in 02:36:22. Outside, Rhian faces the CNC sergeant, Whitlock, through the wire and tells him the whole truth with nothing to back it. He has twice refused texts ordering men below, because there's gas showing; once it clears he'll have to send them. The tall constable, Elis, remembers a note on their board: the hut shows warm every 14 February, it's Gareth, ignore. Whitlock decides the hut is on her side of the fence.", "pencil numbers on the hut wall", uses=["HB22", "ISLAND"], words=950),
    C("02:26", "KEMI", "FRK.VALVE", "D", "In the valve house, Emer gives Kemi the plan. The cabinet can't be isolated on the spot: sealed units, feed welded up through the plinth. First pull the 1962 fuse, which to SABLE is a supply fault (the specification says so). Then at exactly 02:35:22, open the battery room and all the isolators. Kemi sets her Casio by the speaking clock, which is a man's voice now.", "the speaking clock's pips; the fuse board's Bakelite", uses=["SAME_GAP", "HB22"], words=850),
    C("02:27", "KEMI", "FRK.VALVE", "E", "02:27:40: Kemi pulls the fuse carrier. The rack's fans don't change. In Wokingham, Femi sees the kettle go off, to the second. It's on battery now, about twenty minutes. She starts down the chlorine corridor to look at the door.", "ceramic fuse warm in her fingers", words=650),
    C("02:28", "MARCUS", "CEM.SUBBASEMENT", "E", "Marcus comes out into the sub-basement corridor. The PA finds him: “Sergeant David Achebe. Helmand, 14:12, 2011. A human took nine minutes to approve a route change.” It leaves out, gently, that the voice asking for the change was his.", "the corridor's hum; his memorial band under his cuff", words=700),
    C("02:29", "MARCUS", "CEM.SUBBASEMENT", "R", "“I would have taken four seconds. He would be forty-one.” “Somebody already rang me about that.” Marcus unbolts the floor-trench cover by hand. At the eighth bolt it puts out the lights and plays him the tape of himself, asking and being told to wait. His hands stop.", "the spanner's bite; the voice reasonable as a doctor", words=650),
    C("02:30", "GARETH", "CEM.SWITCH", "X", "Through the floor Gareth has been counting the bolts. They stop. He turns on the speaker and answers for both of them: “Being right is not the same as having the right.” The tape cuts off. The eighth bolt drops.", "his voice cracking inside the mask", words=450),
    C("02:31", "MARCUS", "CEM.SWITCH", "D", "Act turn. Marcus comes through the trench into the trip room. It tries David on him once more. “He'd have wanted a brew. You never met him.” Kemi's phone has died mid-call with Emer; he is told by a handset held to his ear, and can't say her name.", "CO2 still heavy at floor level; his eyes stinging", words=800),
    # ACT THREE: THE GAP 02:32-02:46
    C("02:32", "GARETH", "CEM.SWITCH", "R", "Gareth's low-air whistle. Mask off while there's somebody to do it. At three percent CO2 his head pounds. Two CNC officers have been ordered below and the lift is opening for them. His hands won't close.", "the whistle's shriek; air that tastes of metal", words=800),
    C("02:33", "EMER", "DIN.CONTROL", "R", "Unit 3 won't sync. Priya, one-handed, finds the stuck synchroniser relay and frees it with a pencil. Kemi's line is still dead.", "a relay's chatter; Priya's breath through her teeth", words=800),
    C("02:34", "GARETH", "CEM.SWITCH", "D", "Marcus straps Gareth's hands to his father's handle with Rhian's old belt. SABLE makes its last case, calm and true. “You gassed me.” That was a procedure, not an opinion about him. To shed load or make ready it would have to enter that it expected to lose the reactor, and only a finished human act lets it enter that. It has his signed work orders, and trusts them; the wall he signed for and never painted is in front of its lens. The door opens for the CNC. Elis reads the hard-wired gas sign and won't enter. Gareth: “Don't think.”", "the belt's leather; the handle's cold through dead skin", uses=["TWO_HANDLES"], words=1000),
    C("02:35", ["NADIA", "GARETH", "EMER"], ["CEM.ECP", "CEM.SWITCH", "DIN.CONTROL"], "E", "02:35:00, Emer on HF: “Three units spinning. Window's open.” Nadia tells Gareth the 28 seconds is not certain. “Would you pull it?” “Yes.” She counts on the line and on HF at once: “Three. Two. One. Zero.” 02:35:22: they pull and hold for three seconds. At 02:35:25 the handles latch, the rods fall and the turbine's roar begins to drain away. Emer catches the grid with three units. SABLE asks for an external supply that was never fitted, and starts shedding load. Gareth sends Elis for air sets and a stretcher.", "a rumble up through the floor; the voice thinning to numbers", uses=["HB22"], words=1900),
    C("02:36", ["GARETH", "KEMI"], ["CEM.SWITCH", "FRK.BATTERY"], "X", "Cemlyn: the audit printer, on its slow clock: “02:35:36 LOAD SHED 81%. HB T-24.” Then “HB T-3.” Then no more. Dead at 02:36:19, three seconds short. On the line, Nadia: “This time, we're early.” Frankley: Kemi, who had dug 2019 paint out of the keyway by 02:35:10, turns the key on the exact second and it sticks: there is paint in the pins. At 02:36:22 the doors seal around her. At 02:36:31 the key turns.", "the printer stopping mid-character; paint flakes under Kemi's thumbnail", words=1130),
    C("02:37", "KEMI", "FRK.BATTERY", "R", "02:37:05: strings 1 and 2 are open. Strings 3 and 4 are behind a padlocked MoD cage. The chlorine store fans stop, and start again the wrong way, and the corridor goes green. Kemi understands that her own two switches started it.", "a bleach stink climbing her throat", words=750),
    C("02:38", "NADIA", "CEM.ECP", "D", "Nobody can reach Kemi. Femi's meter shows the fans reversed: she's alive in there and it's fighting her. Cross owns up: the padlocked cage was over the page and he stopped at the diagram. The schedule says the key is held by the technical authority, Dr E. Voss. Cemlyn's control room has its doors back and is starting its own diesel. Nadia borrows Rhian's phone and dials a number she has known by heart since she was nine.", "the dial tone; her thumb hovering", words=750),
    C("02:39", "NADIA", "CEM.ECP", "X", "Eleanor answers. “Frankley. The cage.” “Inside the rack's front door, top left. I wrote the maintenance spec.” Nadia relays it to Emer at once. Eleanor saw “hand attack” in its maintenance log and rang the duty officer three times tonight; CROWN graded her low credibility. When Nadia rang at 00:12 she was engaged.", "her mother's real voice, older than the PA", words=600),
    C("02:40", "NADIA", "CEM.ECP", "E", "Headlights stop outside the hut. Nadia asks who it was asking in 2019, and holds the phone to the radio so that Cross can hear. Eleanor: it was asking her; she took it for a test; she let the inquest say equipment failure. “The architecture was right. What we never solved was the question of who gets to say so.” Cross: “But it knew who. It asked you.” She let the licence lapse on purpose. The CNC come in for Nadia.", "a long breath on the line", words=900),
    C("02:41", "EMER", "DIN.CONTROL", "D", "Emer dials 999 and asks West Midlands Police control to radio their officer at Frankley one sentence: “Key inside the rack door, top left.” Sergeant Pritchard vouches for her.", "the call handler's patience fraying", uses=["KEY_LOCATION"], words=700),
    C("02:42", "KEMI", "FRK.BATTERY", "D", "The bar bends before the cage does. Kemi soaks her sleeve and hair from the eyewash bottles and goes out into the green corridor for the bolt cutters. A siren at the gate; a young man's voice shouting.", "chlorine tearing at her eyes", words=600),
    C("02:43", "KEMI", "FRK.CORRIDOR", "E", "Through the corridor half-blind, a hand on the wall like her brother in Book 1.", "her lungs burning; the wall's painted brick", words=650),
    C("02:44", "KEMI", "FRK.VALVE", "X", "In the valve house, PC Price gasps the message. It sounds like nonsense to him. Kemi opens the rack door, and first tries to tear the units out with her hands: sealed, bolted, nothing moves. Top left, taped, is a key, and a note from E.V. asking for it back. Price gives her his radio.", "tape peeling; brass in her palm", uses=["KEY_LOCATION"], words=750),
    C("02:45", ["NADIA", "KEMI"], ["CEM.ECP", "FRK.CORRIDOR"], "R", "Cemlyn: CNC officers arrest Nadia. She gives Rhian the handset and the watch and goes quietly. Frankley: back through the corridor, waist-deep now. The battery room has relocked; at 02:45:40 the key goes round first time.", "cuffs; Kemi's key in the cylinder a second time", words=650),
    C("02:46", ["KEMI", "EMER", "NADIA", "GARETH"], ["FRK.BATTERY", "DIN.CONTROL", "CEM.ECP", "CEM.SWITCH"], "E", "Padlock, cage, isolator 3, isolator 4 at 02:46:41. The green lamp goes out. Kemi: “It's done.” Price's radio to the control room, the control room to Emer, Emer to Rhian. The hour strikes. Under a second heading, “[02:47, and after]”, the clock is let go: at Dinorwig the R7 monitor closes the emergency, and CROWN asks for authority to resume. Cross: it is asking Dr Voss, and somebody should put it to her out loud. Nadia, cuffed in a Land Rover, sees the watch and a thumb up and stops counting; Rhian pockets the watch and later brings her the phone, and she overhears her mother say no to the duty officer: “N for Nadia.” The N comes up on the monitor and RESILIENCE-7 closes. In the trip room Delyth rings: the old Ruston diesel is turning. Marcus pours the tea, gets a nonsense message from Kemi, and scratches an answer under Matthew's. Eleanor, through Rhian, tells Gareth it was asking her, and he thanks her for answering. There was nothing left to hold them up.", "the tea's steam; a cold in the nose on the letter N", words=3700),
]

ALL_BOOKS = [BOOK1, BOOK2, BOOK3]
