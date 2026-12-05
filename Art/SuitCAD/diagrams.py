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
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

OUT = os.path.join(os.path.dirname(__file__), "out", "diagrams")
os.makedirs(OUT, exist_ok=True)

INK = "#1b1f24"
BLUE, ORANGE, GREEN, GREY, PURPLE = "#4a8fd8", "#f2a33a", "#2f8a4b", "#9aa3ad", "#7a5cc4"


def card(ax, x, y, w, h, title, body="", color=BLUE, fs=11, bfs=8.6, light=True):
    """A rounded box with a bold title and a smaller body."""
    face = color + ("2a" if light else "")
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.008,rounding_size=0.012",
                                fc=face, ec=color, lw=1.6))
    ax.text(x + 0.012, y + h - 0.016, title, fontsize=fs, weight="bold", va="top", color=INK)
    if body:
        ax.text(x + 0.012, y + h - 0.016 - fs * 0.0042, body, fontsize=bfs, va="top",
                color="#33393f", linespacing=1.35)


def arrow(ax, a, b, color=INK, style="-|>", lw=1.4, ls="-"):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle=style, mutation_scale=13, color=color, lw=lw, ls=ls))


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
    ax.text(0.03, 0.965, "The software you build: the Arcadium Suit SDK, layer by layer", fontsize=18, weight="bold", va="top")
    ax.text(0.03, 0.925, "Orange = you write it.  Grey = you use an existing open-source library.  "
            "Each layer only talks to the one below it, so any piece can be swapped later.",
            fontsize=10, color="#555", va="top")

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
    ax.text(0.03, 0.96, "How the suit software becomes the brain software", fontsize=18, weight="bold", va="top")
    ax.text(0.03, 0.915, "The pipeline is the same at every stage: read a body signal -> timestamp it -> clean it -> decode what the player means "
            "-> send the game an event.  Only the sensor changes.", fontsize=10, color="#555", va="top")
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
        ax.text(x + 0.012, 0.845, tag, fontsize=10, color="#555")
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
        arrow(ax, (xx, 0.38), (xx, 0.48), color="#2f8a4b", style="<|-|>", ls="--")
    fig.savefig(os.path.join(OUT, "brain_path.png"), dpi=130)
    plt.close(fig)


# ----------------------------------------------------------------------
# 3. Hilt wiring
# ----------------------------------------------------------------------
def hilt_wiring():
    fig, ax = new(15, 9)
    ax.text(0.03, 0.96, "Hilt wiring (one hilt)", fontsize=18, weight="bold", va="top")
    ax.text(0.03, 0.915, "Everything runs from one 1S LiPo. The XIAO ESP32-S3 charges it through its USB-C port (battery pads on the back).",
            fontsize=10, color="#555", va="top")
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


if __name__ == "__main__":
    sdk_stack()
    brain_path()
    hilt_wiring()
    print("diagrams ->", OUT)
