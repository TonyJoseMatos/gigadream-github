"""
GIGADREAM // GITHUB PORTAL — CLI
Live GitHub profile transmission in four polished modes.

Run:
    gigahub
    gigahub --user TonyJoseMatos --mode portal --sound
    gigadream-github --pick
"""

import argparse
import json
import os
import random
import sys
import threading
import time
from pathlib import Path

from .art import MODES, build_frames, build_readme_card, render_frame, COLORS
from .effects import (
    chromatic_frame,
    clear_screen,
    draw_hud,
    draw_static_footer,
    flash_frame,
    hide_cursor,
    run_repo_vortex,
    show_cursor,
    transition_shimmer,
    typewriter_reveal,
)
from .github_api import ProfileData, fetch_profile
from .sound import play_ambient_layer, play_sequence

CONFIG_PATH = Path(__file__).parent / "config" / "default.json"
MODE_CHOICES = ["transmission", "glitch", "static", "portal", "animate"]


def load_config():
    with open(CONFIG_PATH, encoding="utf-8") as f:
        return json.load(f)


def print_header(config, profile: ProfileData, mode: str = ""):
    hub = config["gigahub"]
    branding = config["branding"]
    mode_line = ""
    if mode and mode in MODES:
        info = MODES[mode]
        mode_line = (
            f"{COLORS['starjet_gold']}   ▸ {info['label'].upper()}"
            f"{COLORS['dim']} — {info['tagline']}{COLORS['reset']}\n"
        )
    live = "" if profile.cached else f"{COLORS['github_green']}   ● LIVE SYNC{COLORS['reset']}\n"

    print(f"""
{COLORS['portal_pink']}{COLORS['bold']}
   ▄▄▄▄▄▄▄▄▄▄▄  ▄▄▄▄▄▄▄▄▄▄▄  ▄▄▄▄▄▄▄▄▄▄▄  ▄▄▄▄▄▄▄▄▄▄▄ 
  ▐░░░░░░░░░░░▌▐░░░░░░░░░░░▌▐░░░░░░░░░░░▌▐░░░░░░░░░░░▌
   ▀▀▀▀▀▀▀▀▀▀▀  ▀▀▀▀▀▀▀▀▀▀▀  ▀▀▀▀▀▀▀▀▀▀▀  ▀▀▀▀▀▀▀▀▀▀▀ 
{COLORS['reset']}{COLORS['gigadream_cyan']}
          {hub['title']}
{COLORS['reset']}{COLORS['starjet_gold']}
     {hub['subtitle']}
{COLORS['reset']}
{COLORS['sandtech_green']}   USER ▸ @{profile.login}  •  REPOS ▸ {profile.public_repos}  •  TERRA II ORBIT{COLORS['reset']}
{live}{mode_line}""")
    print(f"{COLORS['dim']}   {branding['author']}  |  {branding['handle']}  |  {branding['studio']}{COLORS['reset']}\n")


def _resolve_mode(mode: str) -> str:
    return "transmission" if mode == "animate" else mode


def _resolve_intensity(args, config, mode: str) -> float:
    if args.intensity is not None:
        return max(0.0, min(1.0, args.intensity))
    return config.get("modes", {}).get(mode, {}).get("intensity", MODES[mode]["default_intensity"])


def _resolve_speed(args, config, mode: str) -> float:
    if args.speed is not None:
        return args.speed
    return config.get("modes", {}).get(mode, {}).get("speed", MODES[mode]["default_speed"])


def _start_sound(args, duration: int):
    if not args.sound:
        return
    print(f"{COLORS['orbital_purple']}[GIGAHUB] Sound layer engaged...{COLORS['reset']}")
    threading.Thread(
        target=play_ambient_layer,
        args=(["beach", "orbital", "commit"], duration + 2),
        daemon=True,
    ).start()


def _sound_hit(args, vibes=None):
    if args.sound:
        play_sequence(random.choice(vibes or ["commit", "portal", "starjet"]), 0.5, 0.7)


def _finale(config, profile, args, frames, intensity: float):
    clear_screen()
    print_header(config, profile)
    print(render_frame(frames[0], intensity * 0.55, args.color))
    print(f"\n{COLORS['starjet_gold']}{COLORS['bold']}    GITHUB TRANSMISSION COMPLETE. PORTAL STAYS OPEN.{COLORS['reset']}")
    print(f"{COLORS['github_green']}    → {profile.html_url}{COLORS['reset']}")
    print(f"{COLORS['dim']}    Fork it. Star it. No masters. Only gigadream.{COLORS['reset']}\n")


def run_transmission(config, profile, args, frames):
    intensity = _resolve_intensity(args, config, "transmission")
    speed = _resolve_speed(args, config, "transmission")
    duration = args.duration or config["gigahub"]["duration_default"]

    _start_sound(args, duration)
    hide_cursor()
    start = time.time()
    frame_idx = 0
    prev_idx = 0

    try:
        while time.time() - start < duration:
            elapsed = time.time() - start
            curr = frame_idx % len(frames)

            if frame_idx > 0 and frame_idx % len(frames) == 0:
                for shimmer in transition_shimmer(frames[prev_idx], frames[curr], 3, intensity):
                    clear_screen()
                    print_header(config, profile, "transmission")
                    print(shimmer)
                    print(draw_hud("transmission", elapsed, duration, intensity, frame_idx, login=profile.login))
                    time.sleep(speed * 0.3)

            clear_screen()
            print_header(config, profile, "transmission")
            print(render_frame(frames[curr], intensity, args.color))
            print(draw_hud("transmission", elapsed, duration, intensity, frame_idx,
                            extra="PROFILE FRAMES  •  REPO DATA LIVE", login=profile.login))

            if args.sound and random.random() < 0.25:
                _sound_hit(args)
            time.sleep(speed)
            prev_idx = curr
            frame_idx += 1
    finally:
        show_cursor()

    _finale(config, profile, args, frames, intensity)


def run_glitch(config, profile, args, frames):
    intensity = _resolve_intensity(args, config, "glitch")
    speed = _resolve_speed(args, config, "glitch")
    duration = min(5.0, (args.duration or config["gigahub"]["duration_default"]) * 0.4)

    _start_sound(args, int(duration) + 4)
    hide_cursor()
    start = time.time()
    burst = 0

    try:
        print(f"{COLORS['glitch_red']}{COLORS['bold']}    ⚡ REPO GLITCH STORM ⚡{COLORS['reset']}\n")
        time.sleep(0.4)

        while time.time() - start < duration:
            clear_screen()
            print_header(config, profile, "glitch")
            rendered = render_frame(random.choice(frames), intensity, args.color)
            if random.random() < 0.5:
                rendered = chromatic_frame(rendered, intensity)
            if random.random() < 0.15:
                rendered = flash_frame(rendered, random.choice(list(COLORS.values())[:8]))

            print(rendered)
            print(draw_hud("glitch", time.time() - start, duration, intensity, burst,
                            extra="COMMIT SCRAMBLE  •  SIGNAL UNSTABLE", login=profile.login))

            if args.sound:
                play_sequence(random.choice(["commit", "starjet"]), 0.6, 0.3)
            time.sleep(speed * (0.55 + random.random() * 0.45))
            burst += 1

        print(f"\n{COLORS['gigadream_cyan']}    ◈ Resolving profile… locking transmission…{COLORS['reset']}\n")
        time.sleep(0.5)
    finally:
        show_cursor()

    args.intensity = intensity * 0.4
    run_transmission(config, profile, args, frames)


def run_static(config, profile, args, frames):
    intensity = _resolve_intensity(args, config, "static")
    card = render_frame(build_readme_card(profile), intensity, args.color)

    if args.sound:
        play_sequence("orbital", 0.35, 1.8)

    hide_cursor()
    try:
        clear_screen()
        print_header(config, profile, "static")

        def refresh(body: str):
            clear_screen()
            print_header(config, profile, "static")
            sys.stdout.write(body)
            sys.stdout.flush()

        typewriter_reveal(card, on_line=refresh)
        print(draw_static_footer())
        time.sleep(1.0)
    finally:
        show_cursor()


def run_portal(config, profile, args, frames):
    intensity = _resolve_intensity(args, config, "portal")
    speed = _resolve_speed(args, config, "portal")
    duration = args.duration or config["gigahub"]["duration_default"]

    _start_sound(args, duration)

    def header():
        print_header(config, profile, "portal")

    run_repo_vortex(
        profile, duration, speed, intensity, args.color,
        header_fn=header,
        sound_hit=lambda: _sound_hit(args, ["portal", "commit"]) if args.sound else None,
    )
    _finale(config, profile, args, frames, intensity * 0.5)


def print_mode_picker(config, profile):
    clear_screen()
    print_header(config, profile)
    print(f"{COLORS['gigadream_cyan']}{COLORS['bold']}    SELECT GITHUB TRANSMISSION MODE{COLORS['reset']}\n")
    for i, key in enumerate(["transmission", "glitch", "static", "portal"], 1):
        info = MODES[key]
        print(f"  {COLORS['starjet_gold']}[{i}]{COLORS['reset']} "
              f"{COLORS['portal_pink']}{info['label']}{COLORS['reset']}"
              f"{COLORS['dim']} — {info['tagline']}{COLORS['reset']}")
    print(f"\n{COLORS['dim']}  Press 1–4 (or q to quit){COLORS['reset']}\n")
    try:
        choice = input(f"  {COLORS['github_green']}▸ {COLORS['reset']}").strip().lower()
    except EOFError:
        return "transmission"
    mapping = {"1": "transmission", "2": "glitch", "3": "static", "4": "portal"}
    if choice in mapping:
        return mapping[choice]
    if choice in ("q", "quit", "exit"):
        sys.exit(0)
    return "transmission"


MODE_RUNNERS = {
    "transmission": run_transmission,
    "glitch": run_glitch,
    "static": run_static,
    "portal": run_portal,
}


def main():
    config = load_config()
    parser = argparse.ArgumentParser(
        description="GIGADREAM // GITHUB PORTAL — Live GitHub profile CLI",
        epilog="Modes: transmission • glitch • static • portal",
    )
    parser.add_argument("-m", "--mode", choices=MODE_CHOICES, default="transmission")
    parser.add_argument("-u", "--user", default=config["gigahub"]["default_user"],
                        help="GitHub username to transmit")
    parser.add_argument("--pick", action="store_true", help="Interactive mode picker")
    parser.add_argument("-i", "--intensity", type=float)
    parser.add_argument("-s", "--speed", type=float)
    parser.add_argument("-d", "--duration", type=int)
    parser.add_argument("--sound", action="store_true")
    parser.add_argument("--color", choices=["full", "minimal", "none"], default="full")
    parser.add_argument("--token", default=os.environ.get("GITHUB_TOKEN"),
                        help="GitHub token (or GITHUB_TOKEN env) for higher rate limits")
    parser.add_argument("--export", action="store_true",
                        help="Export profile card to gigadream_github.txt")
    args = parser.parse_args()

    print(f"{COLORS['dim']}  Fetching GitHub profile @{args.user}...{COLORS['reset']}")
    profile = fetch_profile(args.user, token=args.token,
                            repo_limit=config["gigahub"]["repo_limit"])
    frames = build_frames(profile)

    mode = _resolve_mode(args.mode)
    if args.pick:
        mode = print_mode_picker(config, profile)

    clear_screen()
    print_header(config, profile, mode)

    try:
        MODE_RUNNERS[mode](config, profile, args, frames)
        if args.export:
            with open("gigadream_github.txt", "w", encoding="utf-8") as f:
                f.write(build_readme_card(profile))
            print(f"{COLORS['sandtech_green']}    → Exported to gigadream_github.txt{COLORS['reset']}")
    except KeyboardInterrupt:
        show_cursor()
        clear_screen()
        print_header(config, profile)
        print(render_frame(frames[0], 0.1, args.color))
        print(f"\n{COLORS['portal_pink']}    Transmission cut. @{profile.login} remains. GIGADREAM eternal.{COLORS['reset']}\n")


if __name__ == "__main__":
    main()