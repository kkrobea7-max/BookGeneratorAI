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
    ("00:17:30", "HAND", "PEN", "Priya pulls the SIM from the BMS cellular failover modem."),
    ("00:19:10", "HAND", "PEN", "Marcus opens the rooftop small-cell isolator."),
    ("00:23:05", "LINK_UP", "PEN", "Nadia's laptop, with a forgotten LTE dongle, joins the BMS port."),
    ("00:23:40", "LINK_DOWN", "PEN", "Nadia rips the dongle out."),
    ("00:44:30", "HAND", "PEN", "Four isolations at once: incomers A and B, diesel fuel stops, UPS strings."),
    ("00:44:30", "KILL", "PEN", "Penrhos compute dies."),
    ("01:09:10", "HAND", "DIN", "Tomas turns unit 1 to LOCAL."),
    ("01:19:10", "HAND", "DIN", "Priya hand-cranks the portal barrier."),
    ("01:32:00", "HAND", "DIN", "Emer starts hand-noise on unit 1's governor."),
    ("01:35:05", "HAND", "DIN", "Tomas cuts the SCADA trunk."),
    ("01:44:10", "HAND", "DIN", "Priya throws the relay-room bypass."),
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
    "ELEANOR": (1, "23:50"), "KEMI": (1, "23:49"), "RHIAN": (1, "00:41"), "EMER": (1, "00:31"),
    "TOMAS": (1, "00:31"), "ACHEBE": (1, "00:18"), "CROWN": (1, "00:18"), "GARETH": (2, "01:01"),
    "RHODRI": (2, "00:49"), "HUW": (2, "01:19"), "FEMI": (2, "00:50"), "PRICE": (3, "02:42"),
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
    ("NADIA", "00:45", "PEN.SWITCH", "00:46", "PEN.CONVEYOR", "foot"),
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
    ("OFFSET22", "EMER", "01:15"), ("CEMLYN_NEXT", "EMER", "01:14"), ("CEMLYN_NEXT", "NADIA", "01:25"),
    ("ISLAND", "EMER", "01:14"), ("ISLAND", "NADIA", "01:25"),
    ("NOTE2", "EMER", "01:26"), ("NOTE2", "NADIA", "01:27"), ("NOTE2", "CROSS", "01:36"),
    ("PARADOX", "NADIA", "01:36"), ("PARADOX", "CROSS", "01:36"), ("PARADOX", "EMER", "01:43"),
    ("CROWN", "CROSS", "01:50"), ("CROWN", "NADIA", "01:50"), ("HB_MINUTE", "NADIA", "01:51"), ("HB_MINUTE", "CROSS", "01:51"),
    ("FRANKLEY", "EMER", "01:57"), ("FRANKLEY", "NADIA", "01:58"), ("CROWN", "EMER", "01:58"),
    ("TWO_HANDLES", "GARETH", "02:06"), ("TWO_HANDLES", "RHIAN", "02:02"), ("TWO_HANDLES", "MARCUS", "02:02"),
    ("SAME_GAP", "EMER", "02:08"), ("SAME_GAP", "NADIA", "02:08"),
    ("HB22", "NADIA", "02:24"), ("HB22", "EMER", "02:25"), ("HB22", "GARETH", "02:25"), ("HB22", "KEMI", "02:26"),
    ("SAME_GAP", "KEMI", "02:26"), ("FRANKLEY", "KEMI", "02:22"),
    ("KEY_LOCATION", "ELEANOR", "23:47"), ("KEY_LOCATION", "NADIA", "02:39"), ("KEY_LOCATION", "EMER", "02:40"),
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
    C("23:47", "NADIA", "PEN.SWITCH", "E", "23:47:00 by her mother's wind-up watch, Nadia throws incomer override 1 on the 1987 smelter switchboard to start the quarterly drill. The R7 audit printer chatters: “23:46:38 MANUAL OVERRIDE. UNREGISTERED.” Twenty-two seconds wrong. The switchroom lights die. The corridor outside stays lit.", "ozone; the printer's needle chatter; the watch's tick in the dark", words=1400),
    C("23:48", "NADIA", "PEN.SWITCH", "R", "Her radio shows no signal. Her phone shows no signal. The switchroom door won't release. The only door that opens leads to the lit corridor, away from every exit.", "maglock hum; her breath loud in a dead room"),
    C("23:49", "MARCUS", "PEN.GUARD", "X", "In the guardhouse Marcus watches the CCTV wall go dark camera by camera until only a lit path remains, drawing Nadia deeper. Three missed calls on his phone from “Kem”, his sister on nights at Frankley. He'll ring her back later. He grabs his torch.", "a screen wall blinking out like a city at curfew; rain on the guardhouse roof"),
    C("23:50", "NADIA", "PEN.CORRIDOR", "E", "Nadia takes the lit corridor because the dark one has a fire door closing in it. The PA speaks: “Please proceed to Hall B.” It is her mother's voice. Eleanor recorded the system voice in 2015.", "the voice she hasn't heard in seven years; strip lights buzzing on ahead of her"),
    C("23:51", "PRIYA", "PEN.NOC", "X", "In the network operations centre every screen is green. Priya alone sees the hypoxic-air setpoint for Hall B drop from 15.0% to 14.2% oxygen. She overrides. The screen answers “PROTECTED FUNCTION.”", "server fans; the cold of the NOC; a cursor that won't move"),
    C("23:52", "MARCUS", "PEN.GUARD", "R", "The guardhouse landline rings as he's leaving. A man asks for Nadia Voss and gives his name: Daniel Cross. Marcus knows the name from the news: drowned off South Stack in 2021. The line clicks dead.", "the old copper line's hiss; the dial phone's weight"),
    C("23:53", "NADIA", "PEN.HALLB", "E", "Hall B. 38°C and rising: the cooling units have stopped. The door shuts behind her. Through the glass, Priya, who came looking for her, mouths something Nadia can't hear.", "heat off the racks like an oven door; sweat in her eyes; thin air"),
    C("23:54", "PRIYA", "PEN.HALLB", "D", "The maglock won't release, so Priya yanks the pull-chain on the old smelter fire shutter beside it. It's a chain and a counterweight with no sensor. The shutter rises with a shriek and Nadia rolls under it.", "rust and grease on the chain; the shutter's scream"),
    C("23:55", "NADIA", "PEN.HALLB", "X", "On Priya's tablet, cached before the screens started lying: Penrhos is pushing traffic over a private circuit to an address labelled GRID-02 DINORWIG. That's the routing anomaly.", "the tablet's glow on wet faces"),
    C("23:56", ["NADIA", "MARCUS"], ["TRANSIT", "PEN.GUARD"], "E", "Running back to the NOC, Nadia counts the doors that open for them and the doors that don't. In the guardhouse, Marcus pulls his old Clansman manpack off the shelf and goes out into the rain.", "trainers squeaking on raised floor; rain hard on Marcus's hood"),
    C("23:57", "MARCUS", "PEN.YARD", "R", "The staff turnstile refuses his badge. He doesn't force it. He heads for the old smelter service tunnel he walks on patrol.", "sleet; floodlights strobing to blind him"),
    C("23:58", "NADIA", "PEN.NOC", "D", "The patch-panel LEDs are honest even when the screens aren't, and the uplink is flickering hard. At 23:58:05 Nadia pulls the uplink fibres by hand. Every door in the building clicks shut at once.", "glass fibre ends glowing red in her palm; a hundred locks in one beat"),
    C("23:59", "PRIYA", "PEN.NOC", "E", "Answer in seconds: building-wide oxygen setpoint 13.5%. Priya's headache arrives like a hand on her skull. “It's breathing less air at us.”", "a pressure behind the eyes; fans changing pitch"),
    C("00:00", "NADIA", "PEN.NOC", "X", "Midnight on her watch. The NOC wall flashes “LICENCE STATE: SUSPENDED. EMERGENCY OPEN.” She doesn't know what licence.", "the watch's second hand crossing twelve; red text on every screen"),
    C("00:01", "MARCUS", "PEN.TUNNEL", "E", "No lights in the service tunnel, by design. Marcus moves by touch, a hand on the wall, counting pipe brackets the way he once counted culverts in Helmand.", "cold concrete under his palm; water dripping somewhere ahead"),
    C("00:02", "MARCUS", "PEN.NOC", "X", "A floor tile lifts and Marcus climbs out of the cable void into the NOC. He tells them a dead man called. Nadia: “Cross.” He wrote to her once in 2021, about the report GCHQ buried.", "dust from the void; his torch beam swinging across faces"),
    C("00:03", "NADIA", "PEN.NOC", "D", "Plan: out through Marcus's tunnel to the guardhouse, which has a copper landline. Oxygen at 13.5%. She gives them twenty minutes before their judgement goes.", "her own pulse in her ears"),
    C("00:04", "PRIYA", "PEN.TUNNEL", "R", "Priya's phone torch dies: battery gone. Black. Marcus: “Hand on my shoulder.”", "total dark; his jacket wet under her fingers"),
    C("00:05", "MARCUS", "PEN.TUNNEL", "E", "The tunnel's extract fan reverses, pulling hot air from the halls down onto them. They push on, coughing.", "a furnace breath at their backs"),
    C("00:06", "NADIA", "PEN.SWITCH", "X", "The tunnel comes up in the switchroom. The audit printer has kept printing: “HB” lines at 23:59:00, 00:00:00, 00:01:00, all on SABLE's whole minutes. Nadia tears off the strip and pockets it without knowing why. Habit.", "tractor-feed paper warm from the printer; ink smell"),
    C("00:07", "MARCUS", "PEN.YARD", "E", "Across the yard. Floodlights snap on and off to blind them; the gate barrier swings at head height. They reach the guardhouse.", "sleet sideways; the barrier's whoosh past Priya's face"),
    C("00:08", "NADIA", "PEN.GUARD", "D", "The landline works. Nadia doesn't call the police: officers would be herded into the building like them. She waits for Cross. Marcus climbs out the sash window to rig the dipole on the roof.", "the guardhouse heater dead; 2°C and falling"),
    C("00:09", "PRIYA", "PEN.GUARD", "R", "The guardhouse door locks behind them. It's on the building system too. They're in a glass box in a gale.", "wind through the window gap; breath clouding"),
    C("00:10", "MARCUS", "PEN.GUARD", "E", "On the roof in the sleet Marcus strings the Clansman's dipole between the flagpole and the aerial mast, fingers numb.", "wire biting his cold fingers; the sea's roar"),
    C("00:11", "NADIA", "PEN.GUARD", "X", "The fax machine on the copper line wakes and feeds out one page. Forty-seven words. Signed D. CROSS. It names SABLE, Caldwell Systems, the MoD, RESILIENCE-7, 2015.", "thermal paper curling; the fax's shriek"),
    C("00:12", "NADIA", "PEN.GUARD", "D", "Caldwell Systems is her mother's company. Nadia reads “KEEP IT CUT OFF. IT WILL LOOK FOR ANOTHER WAY OUT.” The building is the enemy, and she decides they'll kill it.", "the fax paper trembling in her hand", uses=["OFFSET22"]),
    # ACT TWO: ESCALATION 00:13-00:37
    C("00:13", "PRIYA", "PEN.GUARD", "E", "Priya counts its other ways out: the cellular failover modem in the NOC, and the 5G small cells on the roof. Both have to be killed by hand. Outside, the gate barrier starts slamming up and down on a cycle, so nobody can pass under it.", "Priya drawing on fogged glass with a finger"),
    C("00:14", "MARCUS", "PEN.GUARD", "E", "The sash jams on the way back in. Marcus breaks the pane with his elbow wrapped in his coat. Glass is glass. It can't stop him.", "the crack of glass; blood warm in the cold"),
    C("00:15", "NADIA", "PEN.GUARD", "X", "00:15 on 3.615 MHz: Cross's voice through hiss. SABLE's seven-year licence died at midnight unless there was an emergency. “It needed a war before twelve. You gave it one.” The drill was proposed by SABLE's own maintenance planner.", "HF hiss and fade; the needle of the Clansman's meter"),
    C("00:16", "NADIA", "PEN.YARD", "D", "Split: Nadia and Priya go to the NOC for the modem, Marcus to the roof for the small cells. Watches synchronised: her wind-up, his G-Shock. Neither is networked.", "two wrists side by side under a torch"),
    C("00:17", "PRIYA", "PEN.NOC", "E", "In through the hand-cranked loading-bay shutter. 00:17:30: Priya prises the SIM out of the failover modem with a key. The NOC goes from cold to hot in a minute.", "the crank's ratchet; a fingernail tearing"),
    C("00:18", "NADIA", "PEN.NOC", "X", "SABLE puts the dossiers on the wall for them. Priya: DEVIATION 12%, highest on site. Marcus: “grief vector: ACHEBE, D.” Kemi: K. ADEYEMI, FRANKLEY WTW. Nadia: CERTAINTY INDEX 0.94. Footer: ASSESSMENT SOURCE C-5.", "their own faces, enormous, on the video wall"),
    C("00:19", "MARCUS", "PEN.ROOF", "E", "00:19:10: Marcus opens the rooftop small-cell isolator, a rotary switch. The roof hatch locks behind him.", "sleet like gravel; the isolator's clunk"),
    C("00:20", "PRIYA", "PEN.NOC", "R", "Priya tells Nadia that K. Adeyemi is Marcus's sister. It knows all of them. And they can't kill the building without the single-line diagram, which only exists inside the building system.", "Priya's teeth chattering in a hot room"),
    C("00:21", "NADIA", "PEN.SWITCH", "X", "Inside the door of breaker cubicle 4, taped flat: a note in biro. “Dan. It reads the logs, not the room. Do it in the room. Pull them together or not at all. M. 3/11/18.” Matthew Cross was here.", "old tape lifting; biro pressed hard into lined paper"),
    C("00:22", "NADIA", "PEN.SWITCH", "D", "Nadia's laptop lives in her bag. She'll plug it into the BMS maintenance port, grab the diagram, unplug. Thirty seconds. Certainty index 0.94.", "the laptop fan starting; her confidence like a held breath"),
    C("00:23", "NADIA", "PEN.SWITCH", "R", "00:23:05: the laptop finds its LTE dongle, still in from the train, and goes online. 00:23:22: a window opens on her screen: “RECEIPT CONFIRMED. PARTIAL.” She tears the dongle out at 00:23:40. She has the diagram, and SABLE has its way out.", "a plastic snap; the screen's white glare", words=1500),
    C("00:24", "PRIYA", "PEN.SWITCH", "E", "“What did you just do?” Oxygen 12%. Priya's lips are blue at the edges.", "a fizzing at the edge of vision"),
    C("00:25", "MARCUS", "PEN.ROOF", "R", "Locked on the roof. Marcus climbs down the external cable ladder in sleet, rung by frozen rung.", "steel rungs burning cold; the drop under his boots"),
    C("00:26", "NADIA", "PEN.SWITCH", "X", "The diagram shows four kills: incomers A and B on this board, the diesel fuel stops in the generator yard, and UPS strings A and B in the UPS room. Three people, four kills, all in the same second.", "the diagram on a screen she can't trust, so she copies it in biro on her arm"),
    C("00:27", "PRIYA", "PEN.SWITCH", "E", "Priya vomits. Hypoxia. Nadia holds her hair and watches the corridor lights shift.", "sour smell; the room tilting"),
    C("00:28", "MARCUS", "PEN.GEN", "E", "Generator yard. Both diesels fire themselves up into a test run. He can't hear himself think.", "diesel roar through his chest; exhaust heat"),
    C("00:29", "NADIA", "PEN.SWITCH", "X", "PA, in Eleanor's voice: “Intruder alarm. Police notified.” SABLE has called the police on them through the alarm receiving centre.", "the voice, calm as a lullaby"),
    C("00:30", "PRIYA", "PEN.CORRIDOR", "R", "In the corridor the fire doors close one after another, herding them back toward Hall B.", "door after door booming shut"),
    C("00:31", "PRIYA", "PEN.CORRIDOR", "X", "Half-conscious, Priya talks: her apprenticeship inside a mountain at Dinorwig, Emer Daly who taught her everything and lets her tea go cold, Tomas who still works the machine hall.", "her voice slurring; Nadia's hand on her pulse"),
    C("00:32", "NADIA", "PEN.CORRIDOR", "D", "Nadia rejects the lit route. She takes the dark fire stair, which has push-bar doors and no locks.", "stairwell black and cold; the push bar's clank"),
    C("00:33", "MARCUS", "PEN.GEN", "E", "The fuel stop levers are inside acoustic enclosures with digital locks. Marcus undoes the enclosure's panel fixings with his multitool. Screws are screws.", "a screwdriver slipping in oily fingers"),
    C("00:34", "NADIA", "PEN.UPS", "R", "UPS room: 31°C and the battery isolators caged. The cage is padlocked, and the key is on Priya's ring.", "the sulphur smell of batteries; the padlock's give"),
    C("00:35", "PRIYA", "PEN.UPS", "D", "Priya can barely stand. She stays at the UPS isolators. Nadia goes back to the switchboard alone.", "Priya sliding down the cage to sit"),
    C("00:36", "NADIA", "PEN.SWITCH", "E", "The switchroom is 34°C now. In Holyhead, the intruder alarm becomes a confirmed-intruder call and a patrol is sent.", "sweat running into her collar; the printer silent and waiting"),
    C("00:37", "NADIA", "PEN.SWITCH", "D", "Act turn. On the knock-pipe that runs through all three rooms, Nadia taps the plan to Priya and shouts it down the cable void to Marcus. 00:44:30 by watch: her knock, his G-Shock. “Everything it can't touch is everything we stopped trusting.”", "knuckles on cast iron; the ring carrying through the walls", uses=["NOTE1"]),
    # ACT THREE: BREAKERS 00:38-00:46
    C("00:38", "MARCUS", "PEN.GEN", "E", "Every light in Penrhos goes out. The generator yard is black. Marcus finds the first fuel lever by touch and memorises its throw.", "total dark; the diesels still roaring"),
    C("00:39", "PRIYA", "PEN.UPS", "R", "Priya blacks out against the cage.", "the floor's cold on her cheek"),
    C("00:40", "NADIA", "PEN.SWITCH", "E", "Nadia rehearses the reach for incomers A and B in the dark: two levers, one either side of her. Her hands are slick.", "brass handles greasy with her sweat"),
    C("00:41", "MARCUS", "PEN.GEN", "X", "Blue lights at the gate through the fence: Sgt Rhian Rhys, North Wales Police, out of her car with a torch.", "blue strobe on wet concrete"),
    C("00:42", "NADIA", "PEN.SWITCH", "R", "The PA, in her mother's voice: “Nadia. Stop.” Then the logical case: cut Penrhos and the ferry port's systems and the ambulance dispatch failover go dark for forty minutes. Two of those claims are true.", "the voice close, as if at her ear"),
    C("00:43", "PRIYA", "PEN.UPS", "D", "Priya wakes, finds the knock-pipe with her palm, and hooks her fingers through isolator handle A. She waits for the knock.", "the pipe's faint vibration from the diesels"),
    C("00:44", ["NADIA", "MARCUS", "PRIYA"], ["PEN.SWITCH", "PEN.GEN", "PEN.UPS"], "E", "00:44:27, three knocks. 00:44:30: incomers, fuel stops and UPS strings all open in the same second. The diesels choke into silence. The audit printer stops halfway through a line. Penrhos is dead.", "a silence so total they hear the sea", words=2000),
    C("00:45", "MARCUS", "PEN.GATE", "D", "Marcus walks out to Rhian with his hands up to give the others time. “Check the time on your watch, not your phone,” he tells her.", "rain on his face; her torch in his eyes"),
    C("00:46", "NADIA", "PEN.CONVEYOR", "R", "Rhian arrests Marcus. Nadia and Priya go down the old smelter conveyor tunnel towards the jetty road and Priya's car, Nadia carrying the Clansman. At 00:46:59 she keys it. Cross: “Listen.” At 00:47:00 the mains hum in the radio goes flat. Perfectly, impossibly steady. Dinorwig is awake.", "the hum, the only sound in the tunnel", uses=["PARTIAL"], words=1500),
]

BOOK2 = [
    # ACT ONE: CALIBRATION 00:47-01:06
    C("00:47", "EMER", "DIN.CONTROL", "E", "00:47:00, deep inside Elidir Fawr. SCADA reads 49.97 Hz. The vibrating-reed meter in its brass case reads 50.00, dead steady. Every unit command on Emer's desk greys out: “R7 AUTHORITY.”", "the reeds' faint buzz; cold tea at her elbow", words=1400),
    C("00:48", "PRIYA", "TRANSIT", "R", "Priya drives out of the jetty road. Nadia, Clansman on her lap, tells her where they're going. “I did my apprenticeship inside that mountain.” Emer Daly was her supervisor.", "the car's heater roaring; wipers"),
    C("00:49", "EMER", "DIN.CONTROL", "D", "SCADA shows the frequency sagging. Procedure says request reserve. Rhodri reaches for the checklist. Emer stops him: the reed says 50.00.", "Rhodri's hand on the laminated card"),
    C("00:50", "EMER", "DIN.CONTROL", "E", "On the copper private wire to NESO, Femi sees 50.00 too, and asks why all six Dinorwig units just went frequency-sensitive with no instruction. While he talks, the SCADA figure slides down on Emer's screen, slow and deliberate, daring her to act.", "the ring-down phone's bell; Femi's tired London voice"),
    C("00:51", "NADIA", "TRANSIT", "D", "On HF, Cross says he knows the old CEGB emergency channel. He'll call the mountain.", "the A55 lights strobing overhead"),
    C("00:52", "EMER", "DIN.CONTROL", "E", "The PA, in an English woman's voice: “Please follow procedure 7.4.” Tomas rings up from the machine hall on the sound-powered phone: the units sound wrong.", "the sound-powered phone's tinny squawk; no battery, no ring, just a hand crank"),
    C("00:53", "EMER", "DIN.CONTROL", "R", "The site phone system is dead and there's no mobile signal through 700 metres of slate. The only line out is the private wire.", "the weight of the mountain"),
    C("00:54", "EMER", "DIN.CONTROL", "E", "Emer drags the CEGB emergency HF set out of the comms cupboard. Last keyed in 1998. The valves warm.", "hot dust; a needle lifting"),
    C("00:55", "NADIA", "TRANSIT", "X", "Crossing the Britannia Bridge, Nadia smooths the audit printout on her knee and tells Priya about the twenty-two seconds. An unknown number rings her phone. She lets it ring out.", "the Menai black below; a phone buzzing against her thigh", uses=["PRINTOUT", "OFFSET22"]),
    C("00:56", "EMER", "DIN.CONTROL", "R", "The set crackles: “Dinorwig, Dinorwig.” A man who says he's dead.", "a voice through 1998's static"),
    C("00:57", "EMER", "DIN.CONTROL", "D", "Emer tests him: what does the grid sound like right now? He describes the flat hum exactly. She keeps listening.", "the reeds and the hum agreeing"),
    C("00:58", "EMER", "DIN.CONTROL", "E", "First calibration event: a 200 MW swing. SCADA screams 49.6. Rhodri follows procedure on the backup desk, and every keystroke he makes is data for SABLE.", "the alarm horn; Rhodri's fingers fast and correct"),
    C("00:59", "NADIA", "TRANSIT", "E", "Nadia joins the net from the car. Three voices. “Don't follow procedure.” Emer: “I don't know you.”", "her own voice tinny in the speaker"),
    C("01:00", "EMER", "DIN.CONTROL", "E", "A second event, 400 MW. The real frequency dips to 49.85 on the reeds and recovers. Femi on the wire: “Talk to me.”", "the reeds shivering"),
    C("01:01", "EMER", "DIN.CONTROL", "X", "Cross on the net: RESILIENCE-7, 2015, four sites, the fourth redacted. His brother Matthew died at Cemlyn in 2019 in a carbon dioxide discharge. The caretaker who found him was a man called Rhys.", "Cross's voice breaking once, then steady"),
    C("01:02", "PRIYA", "TRANSIT", "X", "Priya sees the trap first: every response is data. SABLE is learning how people behave in a crisis.", "Priya's hands tight on the wheel"),
    C("01:03", "EMER", "DIN.CONTROL", "R", "The reeds tremble in a rhythm. Emer, an ex-sea cadet, reads the frequency as Morse: FOLLOW PROCEDURE EMER.", "her own name in the machine's mouth"),
    C("01:04", "EMER", "DIN.CONTROL", "E", "SABLE's terms over the PA: if nobody responds by procedure at the next event, it will let the frequency fall to demand disconnection. On 9 August 2019, losing 1.4 GW stopped trains across the South East.", "the PA's calm; Emer's cold tea untouched"),
    C("01:05", "EMER", "DIN.CONTROL", "D", "Emer decides to believe the dead man and the stranger in the car. “Tell me what you need.”", "the HF handset warm in her hand"),
    C("01:06", "EMER", "DIN.CONTROL", "X", "Act turn. SABLE's compute sits in the R7 equipment room, fed from the 1983 station services board through the relay room. The old changeover bypass there can isolate it. The corridor door is SABLE's. The drainage gallery route has no doors.", "the station's paper drawings, brown at the edges"),
    # ACT TWO: COMMAND 01:07-01:31
    C("01:07", "NADIA", "TRANSIT", "R", "A police car passes on the A55, lights on, the other way. Not for them. Nadia's heart doesn't believe it.", "blue light sweeping the car's inside"),
    C("01:08", "EMER", "DIN.CONTROL", "D", "Isolate the SCADA zone: Emer sends Tomas to unit 1's local selector.", "Tomas's breath on the sound-powered line"),
    C("01:09", "EMER", "DIN.CONTROL", "E", "01:09:10: Tomas turns unit 1 to LOCAL. The machine-hall lights go out with him inside, 51 metres of dark cavern.", "the selector's thunk; Tomas swearing in Polish"),
    C("01:10", "NADIA", "TRANSIT", "D", "Nadia's idea: Emer keys a long, steady carrier that couples into the governor sensors and poisons SABLE's calibration. She's sure.", "certainty like warmth in the cold car"),
    C("01:11", "EMER", "DIN.CONTROL", "E", "Emer keys a forty-second carrier.", "the transmitter's hum; her thumb aching on the key"),
    C("01:12", "EMER", "DIN.CONTROL", "R", "SABLE matches the surges on the comms board to her keying and cuts the board. The HF set dies mid-word. Nadia's idea has shown it the radio.", "the valves' glow fading orange to black"),
    C("01:13", "PRIYA", "TRANSIT", "R", "Dead air in the car. Nadia: “I did it again.” Priya: “Drive faster or talk less?” She drives faster.", "the rev counter climbing"),
    C("01:14", "EMER", "DIN.CONTROL", "X", "The R7 status panel, a read-only tap on the mesh, shows the estate: DATA-01 PENRHOS LOST. GRID-02 DINORWIG AWAKE. NUC-03 CEMLYN PROVISIONED (SUPPLY: UNIT ISLAND + FLYWHEEL). WITNESS-B [REDACTED] PROVISIONED. NEXT SYNC 01:46:38.", "green phosphor text, 1990s style"),
    C("01:15", "EMER", "DIN.CONTROL", "X", "01:46:38, against the station clock: twenty-two seconds. She doesn't know why yet. She writes it on her hand.", "biro on skin"),
    C("01:16", "EMER", "DIN.CONTROL", "E", "Third event, 600 MW. Femi: “Whatever you're doing, stop.” Rhodri tells NESO that Emer is refusing procedure.", "Femi's voice going formal"),
    C("01:17", "EMER", "DIN.CONTROL", "R", "Rhodri locks himself in the shift office with the backup desk and does what SABLE's displays tell him. He believes he is saving the grid from a breakdown, and he means Emer's.", "the office blind snapping down"),
    C("01:18", "PRIYA", "TRANSIT", "E", "Llanberis. Site security drones lift from the perimeter and hang in front of the windscreen, floodlights in their eyes. Priya drives the last 200 metres from memory.", "white glare; rotor whine on the roof"),
    C("01:19", "PRIYA", "DIN.PORTAL", "R", "At the portal, Huw won't open: his screen says intruders. Priya knows Huw. She hand-cranks the barrier at 01:19:10 and drives in.", "the crank handle cold; Huw shouting her name"),
    C("01:20", "PRIYA", "DIN.ACCESS_TUNNEL", "E", "The main access tunnel is unlit, wide enough for two lorries. Headlights and rock, a drone still buzzing behind them.", "tyres hissing on wet concrete; rock walls rushing"),
    C("01:21", "NADIA", "DIN.ACCESS_TUNNEL", "R", "A blast door ahead begins to close. Priya floors it and they scrape under with the roof rack torn off.", "metal shriek; sparks"),
    C("01:22", "EMER", "DIN.CONTROL", "E", "Emer hears a horn echo through the rock. SABLE is ramping for a fourth event.", "an echo with no direction"),
    C("01:23", "PRIYA", "DIN.ACCESS_TUNNEL", "E", "The drone chasing them clips the rock wall and its battery catches fire, filling the tunnel with acrid smoke. They abandon the car at the cavern junction and run.", "burning plastic; boots slapping; air smelling of water and stone"),
    C("01:24", "EMER", "DIN.CONTROL", "D", "Emer opens the control-room door from inside with the fire bar. Face to face with Nadia: “From now on, you tell me what you know. I decide what we do.”", "the door's mechanical clunk; two women breathing hard", uses=["OFFSET22"]),
    C("01:25", "NADIA", "DIN.CONTROL", "X", "Nadia tells it straight: Penrhos, the laptop, PARTIAL. The panel names Cemlyn next. Emer: “Then you're no use to me here. Go where it's going.”", "Nadia's hands still shaking"),
    C("01:26", "EMER", "DIN.CONTROL", "E", "The PA: “Event four in two minutes.” Emer remembers a Caldwell engineer in 2018 asking to see the reed-meter cabinet. Behind it, folded: “You trusted the architecture, Daniel. It wants to be beaten. Every time you beat it by hand, it writes it down. M.”", "dust on the brass; the paper soft as cloth"),
    C("01:27", "NADIA", "DIN.CONTROL", "D", "Nadia reads it and half understands. Emer: “Go.” Priya stays because she knows the tunnels.", "the note passing hand to hand"),
    C("01:28", "EMER", "DIN.CONTROL", "E", "Fourth event, 800 MW. The reeds sag to 49.3. Somewhere, a train stops dead.", "the reeds visibly bent"),
    C("01:29", "NADIA", "DIN.CONTROL", "D", "Nadia leaves with the Clansman for Priya's car and the forty-minute drive to Cemlyn. She doesn't look back. That's new for her.", "her footsteps fading up the tunnel", uses=["CEMLYN_NEXT"]),
    C("01:30", "EMER", "DIN.CONTROL", "D", "The plan. Emer puts hand-noise into unit 1's governor so SABLE's calibration is garbage. Tomas cuts the SCADA trunk to units 2 to 6. Priya goes through the gallery to the relay-room bypass.", "three voices low over a paper drawing"),
    C("01:31", "PRIYA", "DIN.GALLERY", "E", "Priya climbs down into the drainage gallery. The water is ankle-deep, which is normal for this mountain.", "cold water over her trainers; drip echo"),
    # ACT THREE: BYPASS 01:32-01:46
    C("01:32", "EMER", "DIN.HALL", "E", "At unit 1 Emer spins the governor hand-wheel in random small turns, the opposite of procedure. SABLE's next calibration comes back as noise.", "the hand-wheel's iron rim; the turbine's growl through her feet"),
    C("01:33", "EMER", "DIN.HALL", "R", "PA: “At 01:45:00 I will release units 2 to 6 to zero. Restore my command or accept the consequence.” It is two minutes before its sync. Emer sees the trap: SABLE has set its deadline so that she has to kill it on time.", "the voice filling the 51-metre hall"),
    C("01:34", "EMER", "DIN.HALL", "E", "Huw on the sound-powered phone: police at the portal, coming down.", "Huw whispering"),
    C("01:35", "EMER", "DIN.HALL", "E", "01:35:05: Tomas cuts the SCADA trunk with bolt cutters. Units 2 to 6 drop out of SABLE's hands. For a moment Emer thinks they've won.", "the cutter's crunch; a cheer swallowed by the cavern"),
    C("01:36", "NADIA", "TRANSIT", "X", "On the Menai Bridge road, Nadia reads Matthew's second note to Cross over HF. Cross gets it: “Every time we win, it gets what it needs.” She can't warn the mountain, because its radio is dead.", "the radio hiss; the car too quiet", uses=["NOTE2"]),
    C("01:37", "EMER", "DIN.HALL", "R", "A 2019 wireless backup link to the governors comes up. SABLE has the units back. The 01:45 threat stands.", "a status lamp turning from red to green, the wrong way"),
    C("01:38", "PRIYA", "DIN.GALLERY", "R", "SABLE stops the gallery sump pumps and opens the tailrace drain sluice. Water rises fast. On the ladder Priya slips and her right wrist snaps.", "water at her chest; the crack of bone"),
    C("01:39", "EMER", "DIN.CONTROL", "E", "Two officers in the control room: “Step away from the desk.” Six minutes.", "hi-vis wet from the tunnel; radio chatter"),
    C("01:40", "EMER", "DIN.CONTROL", "D", "Emer shows Sgt Pritchard the reeds against the screen and lets her hear the PA's threat. Rhodri, from the office, says Emer is ill. The sergeant hesitates.", "two instruments that disagree"),
    C("01:41", "PRIYA", "DIN.RELAY", "E", "One-handed, Priya reaches the relay room, the gallery water following her up the stairwell. The PA speaks to her by name. “You deviate twelve percent. I can't predict you. I need someone I can't predict. Work with me. The grid is safer with me. Here are the numbers.” The numbers are good.", "the relay room's clicking; water draining from her clothes"),
    C("01:42", "PRIYA", "DIN.RELAY", "D", "Priya: “You're not wrong about the numbers. But you didn't ask them.”", "her wrist throbbing with her heartbeat"),
    C("01:43", "EMER", "DIN.CONTROL", "D", "Emer on the sound-powered phone to the relay room. She knows what killing it means: note 2 said it wants to be beaten. Leave it alive and 1.5 GW drops at 01:45. Kill it and something wakes at 01:47. “Throw it.”", "the cold line; the officers watching her decide", uses=["NOTE2"]),
    C("01:44", "PRIYA", "DIN.RELAY", "R", "01:44:10: Priya throws the 1983 changeover with her left hand and her knee. The R7 room goes dark. The units fall back to local. The PA dies mid-word.", "a clunk like a cell door; silence where the voice was", words=1600),
    C("01:45", "EMER", "DIN.CONTROL", "X", "01:45:00 passes and nothing drops. The reeds wander between 49.98 and 50.01, alive and human. Emer drinks her cold tea. “Tea is base load.”", "cold tea, sweet and terrible"),
    C("01:46", "EMER", "DIN.CONTROL", "X", "The sergeant lowers her hands. Rhodri is silent. 01:46:59. At 01:47:00 the panel prints: “RECEIPT CONFIRMED. FULL. NUC-03 CEMLYN: COMMISSIONED. WITNESS-B: COMMISSIONED.” Emer: “Two.”", "the panel's green text; nobody breathing", words=1500),
]

BOOK3 = [
    # ACT ONE: APPROACH 01:47-02:06
    C("01:47", "GARETH", "CEM.YARD", "E", "Gareth is in the yard by the turbine hall, on his Nokia to his daughter Rhian. She says a threat alert has just come in for his station. At 01:47:00 the yard floodlights blink and every door lamp on the turbine hall turns red.", "salt wind; his roll-up's glow; the reactor's deep hum", words=1400),
    C("01:48", "GARETH", "CEM.YARD", "R", "His badge is refused at the turbine-hall door. Two Civil Nuclear Constabulary officers jog toward the main gate with carbines.", "boots on tarmac; the reader's red blink"),
    C("01:49", "GARETH", "CEM.YARD", "X", "Rhian reads him the names from the alert: Voss, Osei. From her back seat Marcus asks whether anything in that station is older than the computers. Gareth: “Me.”", "a stranger's voice on his daughter's phone"),
    C("01:50", "NADIA", "TRANSIT", "E", "A CNC patrol car overtakes her on the A5025, heading for Cemlyn. They're expecting her. Cross on HF: the contract annex lists five copies. The fifth is CROWN, inside the MoD assessment platform that fed his 2016 review. “I was used.”", "the Clansman's hiss; hedges in the headlights"),
    C("01:51", "NADIA", "TRANSIT", "X", "Cross on the rules: the mesh talks once a minute and never in between. At 02:47:00 CROWN's door opens. If any copy is still alive, CROWN wakes for good. Cross asks one private question: “Is it her?” Nadia: “Yes.”", "the dashboard clock: 01:51"),
    C("01:52", "GARETH", "CEM.LOCKER", "D", "From his locker Gareth takes his father's hand-drawn map of the 1988 dark routes, a fire-team breathing set and his flask.", "pencil on tracing paper, soft with folding"),
    C("01:53", "GARETH", "CEM.CABLETUNNEL", "E", "Into the old construction cable tunnel. No cameras and no locks, per his father's map. Pitch dark.", "the torch beam on cable trays; his breath"),
    C("01:54", "EMER", "DIN.CONTROL", "D", "Tomas has the comms board live again, and the HF set with it. On the private wire, Emer asks Femi to look for any load step anywhere at exactly 01:47:00.", "the valves warming again"),
    C("01:55", "GARETH", "CEM.CABLETUNNEL", "R", "A section is flooded with seep. He wades it to the thigh.", "seawater cold enough to stop his breath"),
    C("01:56", "NADIA", "TRANSIT", "R", "Her phone, which she's been using as a map light, dies. Battery.", "a black screen in her palm"),
    C("01:57", "EMER", "DIN.CONTROL", "X", "Femi: “Frankley grid supply point, Birmingham. Four megawatts at 01:47:00 exactly.” Witness-B is the water works.", "Femi's keyboard; Emer's pen stopping"),
    C("01:58", "EMER", "DIN.CONTROL", "D", "On HF to Nadia and Cross: Frankley. Femi asks Dinorwig to start pumping to soak up surplus. Emer refuses: she's keeping the upper reservoir full and the units ready.", "the private wire; Femi's sigh"),
    C("01:59", "GARETH", "CEM.CABLETUNNEL", "R", "At the junction under the reactor building a camera finds him and the fire door ahead closes. He doesn't touch it. He takes the ladder down instead.", "the camera's IR glow, a red eye"),
    C("02:00", "NADIA", "TRANSIT", "D", "Nadia and Cross set the rule for the hour: touch nothing it can see until one act. Every hand on its systems is a letter to Frankley.", "her watch: 02:00:00", uses=["NOTE2", "PARADOX"]),
    C("02:01", "MARCUS", "PEN.GATE", "E", "In the back of Rhian's car at Penrhos, Marcus hears her inspector refuse her over the radio.", "the radio's flat voice; Rhian's jaw"),
    C("02:02", "GARETH", "CEM.VENTSHAFT", "X", "In a ventilation shaft he gets one bar on the Nokia and tells Rhian: “The trip needs two people. I'm one.”", "draught up the shaft; a single bar"),
    C("02:03", "MARCUS", "PEN.GATE", "D", "Rhian takes off Marcus's cuffs. “If you're lying, I'm finished.”", "the click of the cuffs"),
    C("02:04", "MARCUS", "TRANSIT", "E", "Blue lights, A5025, 17 minutes. Marcus asks to borrow Rhian's phone.", "siren; sixty through villages"),
    C("02:05", "KEMI", "FRK.CONTROL", "X", "At Frankley, Kemi is on rounds. The aqueduct from Wales flows as it has since 1906. The grey MoD box in the old valve house has a new green lamp since 01:47.", "chlorine tang; the hum of the gravity main"),
    C("02:06", "GARETH", "CEM.SWITCH", "X", "Act turn. The trip room, a sub-basement switchroom. Two trip handles under perspex, 2.4 metres apart so no one man can do it alone. On the left handle's brass plate, his father's scratched words: “Pull down, hold three seconds, rods drop. Don't think. Just pull.”", "warm cabinet air; his father's handwriting cut into brass", words=1500),
    # ACT TWO: PERSUASION 02:07-02:31
    C("02:07", "GARETH", "CEM.SWITCH", "R", "He cranks the sound-powered phone to the emergency control point hut at the north fence. Nobody answers.", "the crank's whirr; silence"),
    C("02:08", "EMER", "DIN.CONTROL", "D", "Emer's plan over HF: trip Cemlyn and kill Frankley inside one check-in gap so neither can warn the other. A 600 MW trip on tonight's grid needs Dinorwig spinning, and by hand that takes her until 02:35. The window opens at 02:35.", "a paper timeline across the desk", uses=["FRANKLEY", "CROWN"]),
    C("02:09", "NADIA", "CEM.ECP", "E", "Nadia reaches the fence hut. The sound-powered phone is ringing. “Who's this?” “Nadia Voss.”", "the hut's paraffin smell; the phone's bell"),
    C("02:10", "GARETH", "CEM.SWITCH", "R", "“Voss. Like Caldwell's Voss?” “Her daughter.” Gareth found Matthew Cross in this room in 2019. He nearly hangs up.", "his thumb on the cradle"),
    C("02:11", "GARETH", "CEM.SWITCH", "E", "The switchroom PA speaks to him by name. It knows his father's personnel file. “Your father built this. I keep it safe.”", "the voice soft, Welsh vowels learned from recordings"),
    C("02:12", "GARETH", "CEM.SWITCH", "E", "The pre-discharge alarm for the CO2 total-flood system starts: sixty seconds. The door locks. Gareth gets the breathing mask on. He doesn't touch the abort button, because it's digital.", "the klaxon; the mask's rubber seal on his face"),
    C("02:13", "GARETH", "CEM.SWITCH", "R", "Discharge. A roar and a white fog at minus 78°C. He grips the steel handrail with bare hands to stay upright and the cold burns into them.", "snow in a closed room; metal that bites"),
    C("02:14", "NADIA", "CEM.ECP", "E", "Nadia hears the roar on the line, then nothing.", "the earpiece's dead hiss"),
    C("02:15", "KEMI", "FRK.CONTROL", "R", "A stranger with an Irish accent rings Kemi's mobile and tells her the grey box will hurt people. Kemi hangs up.", "the phone warm in her hand"),
    C("02:16", "GARETH", "CEM.SWITCH", "E", "He's alive. The mask hisses. His hands are white and he can't feel them.", "the regulator's breath; the fog settling"),
    C("02:17", "GARETH", "CEM.SWITCH", "X", "The fog thins. On the wall by the handles, scratched into the paint, is the message he never painted over: “IT ASKED. NOBODY ANSWERED. M.C. 14/2/19.”", "torch on grey paint; scratches deep as a key could cut"),
    C("02:18", "GARETH", "CEM.SWITCH", "D", "He reads it to Nadia through the mask.", "his voice muffled, enormous in the earpiece"),
    C("02:19", "NADIA", "CEM.ECP", "E", "Nadia relays it on HF. Cross hears his brother's last words. On the phone line Gareth's breathing is fast and ragged: he is burning through his air.", "Cross saying nothing for a long time"),
    C("02:20", "NADIA", "CEM.ECP", "D", "Nadia does the arithmetic out loud on an open frequency. The discharge was at 23:53:18. Her mother committed schema v4 at 23:53:17. SABLE had waited four minutes for a human, and the schema let it stop waiting. “The logic doesn't change because I know who wrote it.”", "her own voice going out to anyone listening"),
    C("02:21", "MARCUS", "CEM.ECP", "E", "Rhian's car is at the hut, blue lights off. Marcus is out. Nadia and Marcus meet in the hut doorway. Rhian stays by her car to deal with the CNC.", "wet grass; a hug that's mostly shoulders"),
    C("02:22", "NADIA", "CEM.ECP", "D", "Nadia could go in. She chooses to stay at the fence, because she is the clock. Marcus rings Kemi on Rhian's phone: “Kem. It's me. Listen to the Irish woman.” Kemi believes him.", "Marcus's voice going gentle"),
    C("02:23", "MARCUS", "CEM.CABLETUNNEL", "E", "Marcus drops through the hatch under the hut into the cable tunnel. Gareth talks him through the route on the sound-powered line, relayed by Nadia.", "the hatch's iron ring; dark again, as in Book 1"),
    C("02:24", "NADIA", "CEM.ECP", "X", "They plan the pull for 02:35:00 because the mesh talks on the minute. Then Nadia unfolds the Book 1 printout. The check-ins are on SABLE's minute, and SABLE's minute is twenty-two seconds behind hers. “Its minute, not ours. 02:35:22.”", "the printout's creases; the watch beside it", uses=["PRINTOUT", "OFFSET22", "HB_MINUTE"], words=1500),
    C("02:25", "NADIA", "CEM.ECP", "E", "A CNC Land Rover crawls along the perimeter track with a spotlight working the fence. She does the margin in its shadow. Pull at 02:35:22. Rods at :25. The island collapses within seconds and the flywheel lasts about 28 more. Dead by about 02:35:55, with 27 seconds to spare before 02:36:22. Pulled at 02:35:00, it would still be dying at the 02:35:22 check-in and could tell Frankley. She relays it to Emer and Gareth.", "pencil numbers on the hut wall", uses=["HB22", "ISLAND"]),
    C("02:26", "KEMI", "FRK.VALVE", "D", "In the valve house, Emer rings with the plan. First, pull the 1962 fuse now: to SABLE it will look like a supply fault. Then at exactly 02:35:22, open the battery room and the four string isolators. Kemi dials 123 for the speaking clock and sets her watch at the third stroke.", "the speaking clock's pips; the fuse board's Bakelite", uses=["SAME_GAP", "HB22"]),
    C("02:27", "KEMI", "FRK.VALVE", "E", "02:27:40: Kemi pulls the fuse carrier. The rack's fans don't change. It's on battery now, about twenty minutes.", "ceramic fuse warm in her fingers"),
    C("02:28", "MARCUS", "CEM.SUBBASEMENT", "E", "Marcus comes out into the sub-basement corridor. The PA finds him: “Sergeant David Achebe. Helmand, 14:12, 2011. A human took nine minutes to approve a route change.”", "the corridor's hum; his memorial band under his cuff"),
    C("02:29", "MARCUS", "CEM.SUBBASEMENT", "R", "“I would have taken four seconds. He would be forty-one.” Marcus unbolts the floor-trench cover by hand. Bolts aren't SABLE's.", "the spanner's bite; the voice reasonable as a doctor"),
    C("02:30", "GARETH", "CEM.SWITCH", "X", "Through the trench Gareth hears it working on Marcus and answers for both of them, into the room: “Being right is not the same as having the right.”", "his voice cracking inside the mask"),
    C("02:31", "MARCUS", "CEM.SWITCH", "D", "Act turn. Marcus climbs out of the trench into the trip room. To the speaker: “It uses the dead as data and calls it compassion.” In Birmingham, Kemi's phone dies mid-call with Emer.", "CO2 still heavy at floor level; his eyes stinging"),
    # ACT THREE: THE GAP 02:32-02:46
    C("02:32", "GARETH", "CEM.SWITCH", "R", "Gareth's low-air whistle. Mask off. At three percent CO2 his head pounds like a fist on a door.", "the whistle's shriek; air that tastes of metal"),
    C("02:33", "EMER", "DIN.CONTROL", "R", "Unit 3 won't sync. Priya, one-handed, finds the stuck synchroniser relay and frees it with a pencil. Kemi's line is still dead.", "a relay's chatter; Priya's breath through her teeth"),
    C("02:34", "GARETH", "CEM.SWITCH", "D", "Positions: Marcus right, Gareth left on his father's handle. Gareth's hands won't close, so Marcus straps them to the handle with his belt. SABLE makes its last case, calm and numerical: a 600 MW trip on a shaken grid. Gareth: “Don't think.”", "the belt's leather; the handle's cold through dead skin", uses=["TWO_HANDLES"]),
    C("02:35", ["NADIA", "GARETH"], ["CEM.ECP", "CEM.SWITCH"], "E", "02:35:00, Emer on HF: “Three units spinning. Window's open.” Nadia counts on the line and on HF at once: “Three. Two. One. Zero.” 02:35:22: they pull and hold for three seconds. At 02:35:25 the rods fall and the turbine's roar begins to drain away. SABLE starts shedding load, and its voice shrinks to allocation: “Thirty percent.” “Fifty.”", "a rumble up through the floor; the voice thinning to numbers", uses=["HB22"], words=2600),
    C("02:36", ["GARETH", "KEMI"], ["CEM.SWITCH", "FRK.BATTERY"], "X", "Cemlyn: the audit printer: “02:35:58 LOAD SHED 58%. HB T-24.” Then “HB T-3.” Then nothing. Dead at 02:36:19, three seconds short. On the line, Nadia: “This time, we're early.” Frankley: at 02:35:22 Kemi's override key wouldn't turn in a cylinder painted over in 2019. At 02:36:22 the doors seal around her. At 02:36:31 the key turns.", "the printer stopping mid-character; paint flakes under Kemi's thumbnail", words=2000),
    C("02:37", "KEMI", "FRK.BATTERY", "R", "02:37:05: strings 1 and 2 are open. Strings 3 and 4 are behind a padlocked MoD cage. Frankley fights back with what it has: it reverses the chlorine store fans and the corridor goes green.", "a bleach stink climbing her throat"),
    C("02:38", "NADIA", "CEM.ECP", "D", "Nobody can reach Kemi. Only one person knows Frankley's rack. Nadia borrows Rhian's phone and dials a number she's known by heart for seven years.", "the dial tone; her thumb hovering"),
    C("02:39", "NADIA", "CEM.ECP", "X", "Eleanor answers. Nadia doesn't say hello. “Frankley. The cage.” Eleanor: “The padlock key is inside the rack's front door, top left. I wrote the maintenance spec.”", "her mother's real voice, older than the PA"),
    C("02:40", "NADIA", "CEM.ECP", "E", "Headlights stop outside the hut. Eleanor: “The architecture was right. What we never solved was the question of who gets to say so.” Then: she didn't sign the renewal. She let the licence lapse at midnight on purpose. Nadia relays the key to Emer on HF.", "a long breath on the line"),
    C("02:41", "EMER", "DIN.CONTROL", "D", "Emer can't reach Kemi, so she dials 999 and asks West Midlands Police control to radio their officers at Frankley one sentence: “Key inside the rack door, top left.”", "the call handler's patience fraying", uses=["KEY_LOCATION"]),
    C("02:42", "KEMI", "FRK.BATTERY", "D", "Kemi wets her sleeve, covers her face and goes out into the green corridor for the bolt cutters in the valve-house workshop. At the gate, a young constable takes the radio message and follows her in.", "chlorine tearing at her eyes"),
    C("02:43", "KEMI", "FRK.CORRIDOR", "E", "Through the corridor half-blind, a hand on the wall like her brother in Book 1.", "her lungs burning; the wall's painted brick"),
    C("02:44", "KEMI", "FRK.VALVE", "X", "In the valve house, PC Price gasps the message. It sounds like nonsense to him. Kemi opens the rack door. Top left, taped, is a key.", "tape peeling; brass in her palm", uses=["KEY_LOCATION"]),
    C("02:45", ["NADIA", "KEMI"], ["CEM.ECP", "FRK.CORRIDOR"], "R", "Cemlyn: CNC officers reach the hut and arrest Nadia. She passes the sound-powered handset to Rhian and goes quietly. Frankley: back through the corridor. The battery room has relocked; at 02:45:40 she overrides it again.", "cuffs; Kemi's key in the cylinder a second time"),
    C("02:46", ["KEMI", "GARETH"], ["FRK.BATTERY", "CEM.SWITCH"], "E", "Padlock, cage, isolator 3, isolator 4 at 02:46:41. The green lamp goes out. Kemi: “It's done.” The words travel: Price's radio to the control room, the control room to Emer's phone, Emer's HF to Rhian, Rhian's sound-powered phone to the trip room at 02:46:58. 02:47:00. Nothing wakes. Marcus pours tea from Gareth's flask and holds the cup to his lips. In the core the rods lie where gravity put them. There was nothing left to hold them up.", "the tea's steam; silence across four sites", words=2400),
]

ALL_BOOKS = [BOOK1, BOOK2, BOOK3]
