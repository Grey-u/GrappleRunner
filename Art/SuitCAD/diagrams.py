"""
diagrams.py - the software-stack (SDK) diagram, the road to the brain
software, and the hilt wiring diagram.
=====================================================================

WHAT THIS IS
    Three flat diagrams drawn with matplotlib (a Python charting library),
    saved to out/diagrams/. Edit the text in the lists below and re-run:
        python3 diagrams.py
"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as _fm
# the book's type: TeX Gyre Schola (Century Schoolbook) for titles, Inter for text
for _f in ("/usr/share/texmf/fonts/opentype/public/tex-gyre/texgyreschola-regular.otf",
           "/usr/share/texmf/fonts/opentype/public/tex-gyre/texgyreschola-bold.otf",
           "/usr/share/fonts/opentype/inter/Inter-Regular.otf", "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf",
           "/usr/share/fonts/opentype/inter/Inter-Light.otf"):
    try:
        _fm.fontManager.addfont(_f)
    except Exception:
        pass
plt.rcParams["font.family"] = "Inter"
SERIF = "TeX Gyre Schola"
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

OUT = os.path.join(os.path.dirname(__file__), "out", "diagrams")
os.makedirs(OUT, exist_ok=True)

INK = "#111111"
# one ink, three greys: cards differ by fill tone, not colour
BLUE, ORANGE, GREEN, GREY, PURPLE = "#111111", "#111111", "#111111", "#9a9a9a", "#111111"
FILLS = {"#9a9a9a": "#f4f4f4"}


def card(ax, x, y, w, h, title, body="", color=BLUE, fs=11, bfs=8.6, light=True, gap=None):
    """A plain ruled box: thin black outline, square corners, title in small caps."""
    from matplotlib.patches import Rectangle
    ax.add_patch(Rectangle((x, y), w, h, fc=FILLS.get(color, "white"), ec=INK if color != GREY else "#9a9a9a",
                           lw=0.9, ls="-" if color != GREY else (0, (4, 2))))
    ax.plot([x, x + w], [y + h, y + h], color=INK, lw=2.2 if color != GREY else 0.9)
    ax.text(x + 0.010, y + h - 0.014, title.upper(), fontsize=fs * 0.82, family=SERIF, va="top", color=INK)
    if body:
        ax.text(x + 0.010, y + h - 0.014 - (fs * 0.0042 if gap is None else gap), body, fontsize=bfs,
                va="top", color="#222222", linespacing=1.45, fontweight="light")


def arrow(ax, a, b, color=INK, style="-|>", lw=0.9, ls="-"):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle=style.replace("|>", ">").replace("<|", "<"), mutation_scale=11,
                                 color=INK, lw=lw, ls=ls))


def book_header(ax, x, y, text):
    ax.plot([x, 0.98], [y + 0.012, y + 0.012], color=INK, lw=2.2)
    ax.text(x, y - 0.004, text.upper(), fontsize=17, family=SERIF, va="top", color=INK)
    ax.plot([x, 0.98], [y - 0.048, y - 0.048], color=INK, lw=0.7)


def new(w=16, h=10):
    fig = plt.figure(figsize=(w, h))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    return fig, ax


# ----------------------------------------------------------------------
# 1. The SDK stack: what you build, layer by layer
# ----------------------------------------------------------------------
def sdk_stack():
    fig, ax = new(16, 10.5)
    book_header(ax, 0.03, 0.965, "The software you build: the Arcadium Suit SDK, layer by layer")
    ax.text(0.03, 0.895, "Orange = you write it.  Grey = you use an existing open-source library.  "
            "Each layer only talks to the one below it, so any piece can be swapped later.",
            fontsize=10, color="#222", va="top", fontweight="light")

    L = 0.03
    # Layer 6: apps
    card(ax, L, 0.78, 0.62, 0.11, "6  Games and tools",
         "Grapple Runner (Unreal)   ·   other studios' games   ·   arcade staff panel   ·   research apps", GREEN)
    # Layer 5: client SDKs
    card(ax, L, 0.60, 0.62, 0.15, "5  Client SDKs  (what game developers download)",
         "Unreal plugin: components + Blueprint nodes (GRSuitLink grows into this)\n"
         "Unity package (C# wrapper, later)     Python package (tests, research, tools)\n"
         "All three wrap ONE small C library: libarcsuit  (connect, play effect, read body)", ORANGE)
    # Layer 4: effects + designer
    card(ax, L + 0.64, 0.60, 0.30, 0.29, "Effect format + Designer",
         "A haptic 'clip' file (JSON): time curves\nper channel - pulse, buzz, brake,\nfinger lock, weight position.\n\n"
         "A small editor to draw them and feel\nthem live (like bHaptics Designer or\nMeta Haptics Studio do for theirs).\n\n"
         "Games call  PlayEffect(\"slash_heavy\")\ninstead of driving motors directly.", ORANGE)
    # Layer 3: runtime
    card(ax, L, 0.36, 0.62, 0.21, "3-4  Suit Runtime  (a PC program that runs in the background)",
         "Finds modules on Wi-Fi, keeps the heartbeat, applies each player's safety limits\n"
         "Mixes effects from several games/events into one command per actuator, 500 times a second\n"
         "Calibration: T-pose for the IMUs, per-player maximum for every actuator\n"
         "Records everything with timestamps  ->  publishes every sensor as an LSL stream\n"
         "Leg IMUs -> SteamVR full-body tracking through the SlimeVR server (reuse, don't rewrite)", ORANGE)
    card(ax, L + 0.64, 0.36, 0.30, 0.21, "Libraries it stands on",
         "liblsl (Lab Streaming Layer): timestamps\n   and syncs every signal on the network\n"
         "BrainFlow: one API for OpenBCI and other\n   EEG/EMG boards (for later)\n"
         "SlimeVR server: IMU body tracking\nOpenXR / SteamVR: the headset", GREY)
    # Layer 2: protocol
    card(ax, L, 0.22, 0.94, 0.11, "2  Wire protocol  (the messages in the Build guide tab)",
         "UDP over Wi-Fi.  Module -> PC: readings 100x a second.  PC -> module: pulse / level / balance, plus a heartbeat every 100 ms.\n"
         "Each module announces a short descriptor on connect:  { id: hilt_r, actuators: [weight, exciter], sensors: [buttons], limits: {...} }", ORANGE)
    # Layer 1: firmware
    card(ax, L, 0.04, 0.94, 0.15, "1  Firmware SDK  (one shared library on every ESP32)",
         "Built with PlatformIO + Arduino-ESP32.   Same core on every module: Wi-Fi + discovery, heartbeat failsafe, hard output limits,\n"
         "message parser.   Plus small drivers: N20 + home switch, exciter (PWM/I2S), servos + pots, brake (PWM through a MOSFET),\n"
         "solenoids, ICM-45686 IMUs, AS5600 angle, FSRs, MyoWare EMG.   A new module = the core + its drivers + one descriptor.", ORANGE)
    for y0, y1 in ((0.19, 0.22), (0.33, 0.36), (0.57, 0.60), (0.75, 0.78)):
        arrow(ax, (0.34, y0 + 0.002), (0.34, y1 - 0.002), style="<|-|>")
    fig.savefig(os.path.join(OUT, "sdk_stack.png"), dpi=130)
    plt.close(fig)


# ----------------------------------------------------------------------
# 2. Road from the suit to the brain software
# ----------------------------------------------------------------------
def brain_path():
    fig, ax = new(16, 9)
    book_header(ax, 0.03, 0.96, "How the suit software becomes the brain software")
    ax.text(0.03, 0.89, "The pipeline is the same at every stage: read a body signal -> timestamp it -> clean it -> decode what the player means "
            "-> send the game an event.  Only the sensor changes.", fontsize=10, color="#222", va="top", fontweight="light")
    stages = [
        ("Stage A  (now)", "Haptic suit", "IMUs, angle, force pads,\nbuttons -> Suit Runtime\n-> LSL streams.\n\nYou learn: real-time data,\nsync, safety limits.", ORANGE),
        ("Stage B", "Muscle signals (EMG)", "MyoWare 2.0 on the\nforearm. Detect the grip\nsqueeze ~50 ms before\nthe hilt moves; slash\npower from muscle effort.", ORANGE),
        ("Stage C", "Brain signals (EEG), reading", "OpenBCI Ganglion/Cyton\nvia BrainFlow -> LSL.\nMeasure comfort and\nmotion sickness; game\neases the vignette and\nspeed before you feel ill.", PURPLE),
        ("Stage D", "Decoding intent", "Simple commands from\nEEG + EMG together\n(e.g. 'fire hook' by\nintent). Research level;\nfits a bioengineering\nMSc or lab.", PURPLE),
        ("Stage E  (the dream)", "Full-dive", "Writing sensation into\nthe nervous system.\nNot buildable at home;\nneeds medical research\nand regulation. Stages\nA-D are the road there.", GREY),
    ]
    w, gap, x = 0.172, 0.018, 0.03
    for i, (tag, title, body, col) in enumerate(stages):
        card(ax, x, 0.48, w, 0.34, title, body, col, fs=12.5, bfs=9.6)
        ax.text(x + 0.012, 0.845, tag, fontsize=10, color="#111")
        if i < len(stages) - 1:
            arrow(ax, (x + w + 0.002, 0.65), (x + w + gap - 0.002, 0.65))
        x += w + gap
    # The shared spine
    card(ax, 0.03, 0.12, 0.94, 0.26, "What stays the same (build it once, in Stage A)",
         "Suit Runtime: one process that owns every sensor and actuator, with per-player limits and a heartbeat.\n"
         "LSL streams for every signal, so EEG later is 'just another stream' with the same timestamps as the suit.\n"
         "Recordings of every session (signals + game events) -> the data set you need to train decoders.\n"
         "Game-side 'intent' events (Grip, Slash, Kick, FireHook) that can come from buttons today and muscles or brain later.\n"
         "Safety culture: certified stimulators only, limits in firmware, nothing on the head that sends current.", GREEN, fs=12.5, bfs=10)
    for xx in (0.11, 0.30, 0.49, 0.68):
        arrow(ax, (xx, 0.38), (xx, 0.48), color=INK, style="<|-|>", ls="--")
    fig.savefig(os.path.join(OUT, "brain_path.png"), dpi=130)
    plt.close(fig)


# ----------------------------------------------------------------------
# 3. Hilt wiring
# ----------------------------------------------------------------------
def hilt_wiring():
    fig, ax = new(15, 9)
    book_header(ax, 0.03, 0.96, "Hilt wiring (one hilt)")
    ax.text(0.03, 0.89, "Everything runs from one 1S LiPo. The XIAO ESP32-S3 charges it through its USB-C port (battery pads on the back).",
            fontsize=10, color="#222", va="top", fontweight="light")
    card(ax, 0.40, 0.30, 0.20, 0.45, "XIAO ESP32-S3",
         "D0  ->  DRV8833 AIN1\nD1  ->  DRV8833 AIN2\nD2  ->  PAM8302 A+ (PWM,\n         through 1k + 100nF)\nD3  <-  home switch\nD4  <-  trigger button\nD5  <-  thumb button\nD8  <-  battery / 2 divider\n         (D8 is analog A8)\n\nBAT+ / BAT-  pads\nGND  common", GREEN, fs=13, bfs=10.5)
    card(ax, 0.05, 0.60, 0.22, 0.16, "1S LiPo 702535",
         "3.7 V, ~500 mAh\nred lead -> kill switch -> BAT+\nblack lead -> BAT-", BLUE, fs=12, bfs=10)
    card(ax, 0.05, 0.36, 0.22, 0.17, "Kill switch",
         "slide switch on the battery\nred lead: off = nothing powered\n(motor and exciter stop)", "#d94a3d", fs=12, bfs=10)
    card(ax, 0.72, 0.62, 0.23, 0.14, "DRV8833 motor driver",
         "VM <- BAT+ (after switch)\nAOUT1/AOUT2 -> N20 motor\nGND common", ORANGE, fs=12, bfs=10)
    card(ax, 0.72, 0.42, 0.23, 0.14, "PAM8302 amplifier",
         "VIN <- BAT+,  A- -> GND\nOUT+/OUT- -> exciter (4-8 ohm)\nSD pin -> 3V3 (always on)", ORANGE, fs=12, bfs=10)
    card(ax, 0.72, 0.18, 0.23, 0.17, "Switches",
         "each one: pin -> switch -> GND\n(firmware turns on INPUT_PULLUP,\nso no resistors needed)", GREY, fs=12, bfs=10)
    card(ax, 0.05, 0.10, 0.22, 0.17, "Battery check",
         "2 x 100k resistors from BAT+\nto GND, middle -> D8 (A8)\n(warn below 3.5 V)", GREY, fs=12, bfs=10)
    for a, b in (((0.27, 0.68), (0.40, 0.68)), ((0.16, 0.60), (0.16, 0.53)), ((0.60, 0.69), (0.72, 0.69)),
                 ((0.60, 0.55), (0.72, 0.49)), ((0.60, 0.40), (0.72, 0.27)), ((0.27, 0.18), (0.40, 0.33))):
        arrow(ax, a, b, style="-", lw=2.2)
    fig.savefig(os.path.join(OUT, "hilt_wiring.png"), dpi=130)
    plt.close(fig)


# ----------------------------------------------------------------------
# 4. How the whole suit runs
# ----------------------------------------------------------------------
def suit_runs():
    fig, ax = new(18, 12.5)
    book_header(ax, 0.02, 0.975, "How the suit runs")
    ax.text(0.02, 0.905, "Top: your body moves the rig, the rig's sensors tell the game. Middle: every module on your body talks to the PC "
            "over Wi-Fi. Bottom: one sword hit, millisecond by millisecond.", fontsize=10.5, color="#222", va="top", fontweight="light")
    RED = "#111111"
    # --- Row 1: the rig's mechanics -> sensors -> game
    ax.text(0.02, 0.88, "1  MOVING THE RIG", fontsize=12, weight="bold", color="#111")
    mech = [("Lean", "Tilt gimbal under the pole,\nspring-centred (your R&D log)", "Motion sensor on the pole top\n(ICM-45686)", "Lean forward = run.\nLean back = slow / back up."),
            ("Turn", "Free 360 deg bearing\n+ slip ring for the cables", "Rotary encoder on a rubber\nwheel against the disc rim", "Which way you face\nin the game."),
            ("Crouch", "Office-chair gas spring\ninside the pole, lever release", "Laser distance sensor\n(VL53L1X) on the pole", "Crouch, slide,\nduck under things.")]
    for i, (t, a, b, c) in enumerate(mech):
        y = 0.79 - i * 0.085
        ax.text(0.02, y + 0.035, t, fontsize=13, weight="bold", va="center")
        card(ax, 0.09, y, 0.2, 0.072, "Mechanism", a, GREY, fs=9.5, bfs=8.6, gap=0.018)
        card(ax, 0.33, y, 0.2, 0.072, "Sensor", b, ORANGE, fs=9.5, bfs=8.6, gap=0.018)
        card(ax, 0.57, y, 0.2, 0.072, "In the game", c, GREEN, fs=9.5, bfs=8.6, gap=0.018)
        arrow(ax, (0.29, y + 0.033), (0.33, y + 0.033))
        arrow(ax, (0.53, y + 0.033), (0.57, y + 0.033))
    card(ax, 0.80, 0.62, 0.18, 0.242, "Rig board", "1 ESP32-S3 in the base, mains\npowered (no battery).\nReads all three rig sensors\n100x a second and sends\nthem with the others.\n\nThe rig itself stays passive:\nno motors move you.", BLUE, fs=11, bfs=9, gap=0.022)
    # --- Row 2: body modules -> PC -> headset
    ax.text(0.02, 0.585, "2  THE BODY KIT AND THE PC", fontsize=12, weight="bold", color="#111")
    mods = [("Hilts x2", "IN: buttons\nOUT: sliding weight, exciter", "own 1S battery"),
            ("Gloves x2 (+ wrist pods)", "IN: 5 finger angles\nOUT: 5 finger brakes, palm buzz", "1S in the wrist pod"),
            ("Skin (via leg packs + wrist pods)", "IN: 10 motion sensors, 2 muscle sensors\nOUT: 4 tappers, 4 chest buzzers", "leg packs"),
            ("Knee modules x2", "IN: knee angle, foot pressure\nOUT: knee brake, shin tap", "3S in the leg packs"),
            ("Rig board", "IN: lean, turn, crouch", "mains, in the base")]
    for i, (t, b, pw) in enumerate(mods):
        y = 0.505 - i * 0.074
        card(ax, 0.02, y, 0.29, 0.066, t, b, ORANGE, fs=10, bfs=8.4, gap=0.018)
        ax.text(0.325, y + 0.03, pw, fontsize=8.5, color="#777", va="center")
        arrow(ax, (0.395, y + 0.03), (0.44, 0.40), style="-", lw=0.6)
    card(ax, 0.44, 0.33, 0.13, 0.14, "Wi-Fi router", "Its own 5 GHz network\nfor the suit only.\nUp: readings 100x/s\nDown: commands +\nheartbeat every 100 ms", BLUE, fs=11, bfs=8.8, gap=0.022)
    arrow(ax, (0.57, 0.40), (0.61, 0.40), style="<|-|>")
    card(ax, 0.61, 0.25, 0.17, 0.30, "PC: Suit Runtime", "Finds every module\nApplies each player's limits\nMixes effects, 500x/s\nCalibration (T-pose)\nRecords + LSL streams\n\nIf the game stops, the heartbeat\nstops, and every module lets go\nwithin 0.3 s.", ORANGE, fs=11, bfs=8.8, gap=0.022)
    arrow(ax, (0.78, 0.40), (0.81, 0.40), style="<|-|>")
    card(ax, 0.81, 0.30, 0.17, 0.25, "Grapple Runner (Unreal)", "GRSuitLink plugin\nBody pose -> your avatar\nLean/turn/crouch -> movement\nBlade + kick hits -> effects\n\n-> headset (OpenXR)", GREEN, fs=11, bfs=8.8, gap=0.022)
    # --- Row 3: timeline of a hit
    ax.text(0.02, 0.175, "3  ONE SWORD HIT (target: under 20 ms from the hit to the feeling)", fontsize=12, weight="bold", color="#111")
    ax.plot([0.04, 0.96], [0.1, 0.1], color=INK, lw=1.0)
    evts = [(0, "0 ms", "Blade enters the enemy\nin the game (GRCutter)"), (2, "2 ms", "Runtime turns it into\ncommands, checks limits"),
            (7, "7 ms", "Commands arrive at\nhilt, glove, wrist pod"), (9, "9 ms", "Exciter buzz starts:\nthe bite of the cut"),
            (14, "14 ms", "Finger brakes lock:\nthe blade feels stuck"), (20, "20 ms", "Muscle sensor sees you\npull: blade pulls free")]
    for t, lab, txt in evts:
        x = 0.04 + t / 20 * 0.92
        ax.plot([x], [0.1], "o", mfc="white", mec=INK, mew=1.2, ms=9)
        ax.text(x, 0.125, lab, ha="center", fontsize=10, weight="bold")
        ax.text(x, 0.085, txt, ha="center", va="top", fontsize=8.6, color="#333")
    fig.savefig(os.path.join(OUT, "suit_runs.png"), dpi=130)
    plt.close(fig)


# ----------------------------------------------------------------------
# 5. The haptic skin, in cross-section
# ----------------------------------------------------------------------
def skin_section():
    from matplotlib.patches import Rectangle, FancyBboxPatch as FB
    fig, ax = new(16, 8.5)
    book_header(ax, 0.02, 0.965, "Inside the haptic skin (a shin panel cut through)")
    ax.text(0.02, 0.89, "Like Willie's suit: leather panels over the body. Ours carry the electronics in pockets on the inside, "
            "so the outside stays clean and wipeable.", fontsize=10.5, color="#222", va="top", fontweight="light")
    X0, X1 = 0.05, 0.62
    layers = [  # (name, y, h, colour)
        ("Leather outer, 1.5 mm (veg-tan or PU leather)", 0.70, 0.035, "#9a9a9a"),
        ("Closed-cell foam, 3 mm (spreads the taps, stops rattles)", 0.62, 0.08, "#ffffff"),
        ("Pocket layer: Lycra with Velcro flaps", 0.555, 0.065, "#efefef"),
        ("Breathable mesh liner (washable, against your clothes)", 0.52, 0.035, "#ffffff"),
    ]
    hatches = ["", "..", "", "xx"]
    for (name, y, h, col), ht in zip(layers, hatches):
        ax.add_patch(Rectangle((X0, y), X1 - X0, h, fc=col, ec=INK, lw=0.8, hatch=ht))
    ax.add_patch(Rectangle((X0, 0.38), X1 - X0, 0.14, fc="white", ec="#999", lw=0.8, hatch="////"))
    ax.text((X0 + X1) / 2, 0.45, "your leg (over normal sportswear)", ha="center", fontsize=11, color="#111")
    # pods in pockets
    pods = [(0.12, "white", "Motion sensor pod\n26 x 34 x 11 mm"), (0.30, "#555555", "Tapper pod: solenoid\npushes the foam in"),
            (0.48, "#222222", "Buzzer (LRA)\n10 mm")]
    for x, col, lab in pods:
        w = 0.07 if col != "#222222" else 0.035
        ax.add_patch(FB((x, 0.57), w, 0.045, boxstyle="round,pad=0.003", fc=col, ec="black", lw=1.2))
        ax.text(x + w / 2, 0.80, lab, ha="center", fontsize=9.5)
        ax.plot([x + w / 2, x + w / 2], [0.785, 0.62], color=INK, lw=0.7)
    # the tapper's travel
    ax.annotate("", (0.335, 0.62), (0.335, 0.66), arrowprops=dict(arrowstyle="<->", color=INK, lw=1.0))
    # wire channel
    ax.plot([X0 + 0.01, X1 - 0.01], [0.538, 0.538], color=INK, lw=1.4, ls=(0, (6, 3)))
    ax.text(X1 - 0.01, 0.505, "flat cable in a channel to the nearest pack", ha="right", fontsize=9, color=INK)
    for name, y, h, col in layers:
        ax.plot([X1, X1 + 0.03], [y + h / 2, y + h / 2], color=INK, lw=0.7)
        ax.text(X1 + 0.035, y + h / 2, name, va="center", fontsize=10.5)
    card(ax, 0.66, 0.06, 0.32, 0.36, "How a panel goes on and comes off",
         "1  Each panel has two elastic straps\n    with Velcro: wrap, press, done.\n"
         "2  Pods unclip from their pockets, so\n    the leather can be wiped or\n    replaced without touching the\n    electronics.\n"
         "3  One flat cable per panel, with a\n    plug, to the leg pack or wrist pod.\n"
         "4  Sizes S / M / L per panel; the\n    pods stay the same.", ORANGE, fs=12, bfs=10.5, gap=0.05)
    card(ax, 0.02, 0.06, 0.6, 0.26, "Panels on the full suit",
         "Forearm sleeves x2: motion sensor, muscle sensor (MyoWare 2.0) against the skin through a window\n"
         "Upper-arm sleeves x2: motion sensor\n"
         "Thigh panels x2: motion sensor + tapper     Shin panels x2: motion sensor + tapper\n"
         "Chest panel: 4 buzzers (hits, heartbeat)     Feet: motion sensor on a shoe clip + insole pads\n"
         "The back stays bare: it rests against the spine, so nothing hard goes there.", GREEN, fs=12, bfs=10, gap=0.05)
    fig.savefig(os.path.join(OUT, "skin_section.png"), dpi=130)
    plt.close(fig)


if __name__ == "__main__":
    sdk_stack()
    brain_path()
    hilt_wiring()
    suit_runs()
    skin_section()
    print("diagrams ->", OUT)
