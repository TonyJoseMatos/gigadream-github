"""
GIGAHUB Effects Engine
Repo vortex, HUD, typewriter, chromatic glitch.
"""

import math
import random
import sys
import time
from typing import Callable, List, Optional

from .art import COLORS, glitch, render_frame
from .github_api import ProfileData

PALETTE = [
    COLORS["gigadream_cyan"],
    COLORS["portal_pink"],
    COLORS["starjet_gold"],
    COLORS["orbital_purple"],
    COLORS["sandtech_green"],
    COLORS["wave_blue"],
    COLORS["github_green"],
]
RING_CHARS = "│╱╲─⊹✦⋆·°∴∵◈◉○◎●◐◑◒◓"
PARTICLE_CHARS = "·°∴∵⋆✦⊹◌◍"


def hide_cursor() -> None:
    sys.stdout.write("\033[?25l")
    sys.stdout.flush()


def show_cursor() -> None:
    sys.stdout.write("\033[?25h")
    sys.stdout.flush()


def clear_screen() -> None:
    sys.stdout.write("\033[2J\033[H")
    sys.stdout.flush()


def _colorize(text: str, color: str, bold: bool = False) -> str:
    return f"{color}{COLORS['bold'] if bold else ''}{text}{COLORS['reset']}"


def _pulse_bar(value: float, width: int = 28) -> str:
    filled = int(value * width)
    return _colorize("█" * filled + "░" * (width - filled), COLORS["github_green"])


def draw_hud(mode: str, elapsed: float, duration: float, intensity: float,
             frame_idx: int = 0, extra: str = "", login: str = "") -> str:
    progress = min(1.0, elapsed / duration) if duration > 0 else 0.0
    sync = (math.sin(elapsed * 2.2) + 1) / 2
    user = f"@{login}" if login else "github"

    return "\n".join([
        "",
        _colorize("  ╔" + "═" * 62 + "╗", COLORS["orbital_purple"]),
        f"  ║  MODE ▸ {_colorize(mode.upper(), COLORS['sandtech_green'], True):<24}"
        f"  SYNC ▸ {_pulse_bar(sync)}  {int(progress * 100):>3}%  ║",
        f"  ║  USER  ▸ {_colorize(user, COLORS['github_green'], True):<24}"
        f"  FRAME ▸ {_colorize(str(frame_idx), COLORS['starjet_gold'])}"
        f"   INTENSITY ▸ {_colorize(f'{intensity:.2f}', COLORS['glitch_red'])}  ║",
        f"  ║  {extra[:58]:<58}  ║" if extra else
        f"  ║  GITHUB PORTAL ACTIVE  •  LIVE TRANSMISSION  •  NO MASTERS       ║",
        _colorize("  ╚" + "═" * 62 + "╝", COLORS["orbital_purple"]),
    ])


def draw_static_footer() -> str:
    return f"\n{COLORS['dim']}  ── profile locked • fork the dream • gigadream eternal ──{COLORS['reset']}\n"


def typewriter_reveal(text: str, line_delay: float = 0.04, char_delay: float = 0.007,
                      on_line: Optional[Callable[[str], None]] = None) -> None:
    lines = text.split("\n")
    revealed: List[str] = []
    for line in lines:
        built = ""
        for ch in line:
            built += ch
            block = "\n".join(revealed + [built + COLORS["github_green"] + "▌" + COLORS["reset"]])
            if on_line:
                on_line(block)
            else:
                clear_screen()
                sys.stdout.write(block)
                sys.stdout.flush()
            time.sleep(char_delay)
        revealed.append(built)
        if on_line:
            on_line("\n".join(revealed))
        time.sleep(line_delay)


def chromatic_frame(frame: str, intensity: float) -> str:
    lines = frame.split("\n")
    out = []
    for line in lines:
        if random.random() < intensity * 0.38:
            offset = random.randint(1, 3)
            color = random.choice([COLORS["glitch_red"], COLORS["wave_blue"], COLORS["portal_pink"]])
            out.append(_colorize(" " * offset + line, color))
        else:
            out.append(line)
    return "\n".join(out)


def flash_frame(frame: str, color: str) -> str:
    return _colorize(frame, color, bold=True)


def transition_shimmer(from_frame: str, to_frame: str, steps: int = 3,
                       intensity: float = 0.3) -> List[str]:
    a = from_frame.strip().split("\n")
    b = to_frame.strip().split("\n")
    max_len = max(len(a), len(b))
    results = []
    for step in range(1, steps + 1):
        blend = step / (steps + 1)
        merged = []
        for i in range(max_len):
            la = a[i] if i < len(a) else ""
            lb = b[i] if i < len(b) else ""
            merged.append(lb if random.random() < blend else la)
        results.append(render_frame("\n".join(merged), intensity * blend, "full"))
    return results


def _blit(canvas: List[List[str]], text: str, row: int, col: int) -> None:
    h, w = len(canvas), len(canvas[0])
    for i, ch in enumerate(text):
        c = col + i
        if 0 <= row < h and 0 <= c < w:
            canvas[row][c] = ch


def render_repo_vortex(profile: ProfileData, t: float, width: int = 72, height: int = 22,
                       intensity: float = 0.5, color_mode: str = "full") -> str:
    canvas = [[" " for _ in range(width)] for _ in range(height)]
    cx, cy = width // 2, height // 2 - 1
    repo_names = [r.name for r in profile.repos] or ["gigadream", "portal37"]

    # Commit rain
    for col in range(0, width, 4):
        seed = (col * 13 + int(t * 7)) % 89
        if seed < 24:
            continue
        y = int((t * 1.4 + seed) % (height + 4)) - 2
        ch = random.choice("01abcdef+*#")
        if 0 <= y < height:
            canvas[y][col] = ch

    # Repo orbital rings
    for ri, name in enumerate(repo_names[:5]):
        radius = 7 + ri * 2.2
        speed = 1.4 - ri * 0.2
        steps = max(20, int(radius * 6))
        label = name[: min(14, len(name))]
        angle = t * speed + ri * 0.8
        x = int(cx + math.cos(angle) * radius)
        y = int(cy + math.sin(angle) * radius * 0.42)
        _blit(canvas, label, y, max(0, x - len(label) // 2))

        for i in range(steps):
            a = angle + (i / steps) * math.tau
            px = int(cx + math.cos(a) * radius)
            py = int(cy + math.sin(a) * radius * 0.42)
            if 0 <= px < width and 0 <= py < height and canvas[py][px] == " ":
                canvas[py][px] = RING_CHARS[(i + int(t * 5)) % len(RING_CHARS)]

    title = f"@{profile.login}"
    _blit(canvas, "GIGADREAM // GITHUB", cx - 9, cy - 5)
    _blit(canvas, title, cx - len(title) // 2, cy - 3)
    _blit(canvas, "╔════════════════════╗", cx - 10, cy)
    _blit(canvas, f"║  {profile.public_repos} REPOS  PORTAL OPEN ║", cx - 10, cy + 1)
    _blit(canvas, "╚════════════════════╝", cx - 10, cy + 2)

    core = "◉" if math.sin(t * 5) > 0 else "◎"
    if 0 <= cy + 4 < height:
        canvas[cy + 4][cx] = core

    footer = f"  {profile.followers} followers  •  {profile.name}  •  TERRA II  "
    _blit(canvas, footer[:width], height - 2, max(0, (width - len(footer)) // 2))

    glitch_n = int(intensity * width * height * 0.01)
    for _ in range(glitch_n):
        r, c = random.randint(0, height - 1), random.randint(0, width - 1)
        if canvas[r][c] != " ":
            canvas[r][c] = random.choice(["█", "░", "/"])

    rendered = []
    for row_i, row in enumerate(canvas):
        line = "".join(row).rstrip()
        if not line:
            rendered.append("")
            continue
        if color_mode == "none":
            rendered.append(line)
        elif color_mode == "minimal":
            if "GIGADREAM" in line or "@" in line:
                rendered.append(_colorize(line, COLORS["gigadream_cyan"], True))
            elif "REPOS" in line or "╔" in line:
                rendered.append(_colorize(line, COLORS["portal_pink"]))
            else:
                rendered.append(_colorize(line, COLORS["orbital_purple"]))
        else:
            if cy - 1 <= row_i <= cy + 2:
                color = COLORS["portal_pink"]
            elif "@" in line or "GIGADREAM" in line:
                color = COLORS["github_green"]
            elif row_i >= height - 3:
                color = COLORS["wave_blue"]
            else:
                color = PALETTE[(row_i + int(t * 2)) % len(PALETTE)]
            rendered.append(_colorize(line, color))
    return "\n".join(rendered)


def run_repo_vortex(profile: ProfileData, duration: float, speed: float, intensity: float,
                    color_mode: str, header_fn: Callable[[], None],
                    sound_hit: Optional[Callable[[], None]] = None) -> int:
    hide_cursor()
    start = time.time()
    frame_idx = 0
    try:
        while time.time() - start < duration:
            clear_screen()
            header_fn()
            t = time.time() - start
            print(render_repo_vortex(profile, t, intensity=intensity, color_mode=color_mode))
            print(draw_hud("portal", t, duration, intensity, frame_idx,
                           extra="REPO VORTEX  •  LIVE GITHUB ORBIT", login=profile.login))
            if sound_hit and random.random() < 0.2:
                sound_hit()
            time.sleep(speed)
            frame_idx += 1
    finally:
        show_cursor()
    return frame_idx