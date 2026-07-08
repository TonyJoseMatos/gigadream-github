"""
GIGAHUB Art Engine
Builds animated frames from live GitHub profile data.
"""

import random
import textwrap
from typing import List

from .github_api import ProfileData

COLORS = {
    "reset": "\033[0m",
    "gigadream_cyan": "\033[38;5;51m",
    "portal_pink": "\033[38;5;201m",
    "starjet_gold": "\033[38;5;220m",
    "orbital_purple": "\033[38;5;93m",
    "sandtech_green": "\033[38;5;118m",
    "glitch_red": "\033[38;5;196m",
    "wave_blue": "\033[38;5;39m",
    "github_green": "\033[38;5;82m",
    "bold": "\033[1m",
    "dim": "\033[2m",
    "italic": "\033[3m",
}

MODES = {
    "transmission": {
        "label": "Transmission",
        "tagline": "Profile frames cycle • repo sync live",
        "default_intensity": 0.2,
        "default_speed": 0.34,
    },
    "glitch": {
        "label": "Glitch Storm",
        "tagline": "Repo scramble • chromatic commit burst",
        "default_intensity": 0.52,
        "default_speed": 0.16,
    },
    "static": {
        "label": "Static Lock",
        "tagline": "README card reveal • frozen profile",
        "default_intensity": 0.06,
        "default_speed": 0.05,
    },
    "portal": {
        "label": "Repo Vortex",
        "tagline": "Generative orbit • repos in motion",
        "default_intensity": 0.4,
        "default_speed": 0.08,
    },
}
MODES["animate"] = MODES["transmission"]


def glitch(text: str, intensity: float = 0.2) -> str:
    if random.random() > intensity:
        return text
    glitch_chars = ["█", "▓", "▒", "░", "■", "◉", "◌", "◍", "◐", "◑"]
    out = []
    for ch in text:
        if random.random() < intensity * 0.65 and ch.isalnum():
            out.append(random.choice(glitch_chars))
        elif random.random() < intensity * 0.25:
            out.append(random.choice(["/", "\\", "|", "~", "*", "·"]))
        else:
            out.append(ch)
    return "".join(out)


def _truncate(text: str, width: int) -> str:
    text = text.strip()
    if len(text) <= width:
        return text
    return text[: width - 3] + "..."


def _wrap_bio(bio: str, width: int = 44) -> List[str]:
    lines = textwrap.wrap(bio, width=width) or ["—"]
    return lines[:3]


def _repo_lines(profile: ProfileData, max_repos: int = 6) -> List[str]:
    lines = []
    for repo in profile.repos[:max_repos]:
        star = f"★{repo.stars}" if repo.stars else "·"
        lang = repo.language[:10]
        lines.append(f"  ◈ {repo.name:<22} {lang:<10} {star}")
    if not lines:
        lines.append("  ◈ no public repos in orbit")
    return lines


def build_frames(profile: ProfileData) -> List[str]:
    """Build cinematic frames from live GitHub data."""
    bio_lines = _wrap_bio(profile.bio)
    repo_block = _repo_lines(profile)

    frame_identity = f"""
        ⋆ ˚｡⋆  G I G A D R E A M  //  G I T H U B  ˚｡⋆
              ╔══════════════════════════════════════╗
              ║   @{profile.login:<33}║
              ╚══════════════════════════════════════╝

           ◉  {profile.name:<36}◉
              {profile.company:<36}
              {profile.location:<36}

        🌊  LIVE PROFILE SYNC  •  github.com/{profile.login}
              Beachpunk Protocol • Diamond Riot Open Source
    """

    frame_bio = f"""
        ⋆ ˚｡⋆  G I G A D R E A M  //  G I T H U B  ˚｡⋆
              ╔══════════════════════════════════════╗
              ║         T R A N S M I S S I O N        ║
              ╚══════════════════════════════════════╝

           BIO SIGNAL ─────────────────────────────
              {bio_lines[0]:<44}
              {bio_lines[1] if len(bio_lines) > 1 else '':<44}
              {bio_lines[2] if len(bio_lines) > 2 else '':<44}

        🌊  {profile.blog or profile.html_url:<44}
              @{profile.twitter or profile.login} • TERRA II orbit
    """

    repo_text = "\n".join(repo_block)
    frame_repos = f"""
        ⋆ ˚｡⋆  G I G A D R E A M  //  G I T H U B  ˚｡⋆
              ╔══════════════════════════════════════╗
              ║      R E P O   C O N S T E L L A T I O N      ║
              ╚══════════════════════════════════════╝

{repo_text}

        ★  {profile.public_repos} public repos  •  Latinobionic Git Flow
              No Masters • Open Portal • Push the Dream
    """

    frame_stats = f"""
        ⋆ ˚｡⋆  G I G A D R E A M  //  G I T H U B  ˚｡⋆
              ╔══════════════════════════════════════╗
              ║         O R B I T A L   S T A T S      ║
              ╚══════════════════════════════════════╝

           FOLLOWERS  ▸  {profile.followers:<8}     FOLLOWING  ▸  {profile.following}
           REPOS      ▸  {profile.public_repos:<8}     SINCE      ▸  {profile.created_at}

           SIGNAL     ▸  {profile.html_url}
           COMPANY    ▸  {_truncate(profile.company, 36)}

        ★★  GIGADREAM GITHUB ETERNAL  ★★   PORTAL OPEN
              Sandtech • Beachpunk • No Masters
    """

    top = profile.repos[0] if profile.repos else None
    spotlight = top.name if top else "gigadream-portal37"
    spot_desc = top.description if top else "Terminal ASCII Engine"
    frame_spotlight = f"""
        ⋆ ˚｡⋆  G I G A D R E A M  //  G I T H U B  ˚｡⋆
              ╔══════════════════════════════════════╗
              ║      S P O T L I G H T   R E P O     ║
              ╚══════════════════════════════════════╝

           ★ {spotlight}
              {spot_desc}

           LANG ▸ {top.language if top else 'Python':<12}  STARS ▸ {top.stars if top else 0}
           LAST SYNC ▸ {top.updated if top else 'now'}

        🌊  Clone the dream. Fork the portal. Ship the wave.
              gigadream • portal37 • terra ii
    """

    return [frame_identity, frame_bio, frame_repos, frame_stats, frame_spotlight]


def build_readme_card(profile: ProfileData) -> str:
    """Single static README-style card."""
    bio_lines = _wrap_bio(profile.bio, width=50)
    repo_lines = _repo_lines(profile, max_repos=8)
    repos = "\n".join(repo_lines)

    return f"""
# GIGADREAM // GITHUB PORTAL
## @{profile.login} — {profile.name}

> {bio_lines[0]}
> {bio_lines[1] if len(bio_lines) > 1 else ''}

```
╔══════════════════════════════════════════════════════╗
║  LOCATION   {profile.location:<39}║
║  COMPANY    {_truncate(profile.company, 39):<39}║
║  BLOG       {_truncate(profile.blog or profile.html_url, 39):<39}║
║  REPOS      {str(profile.public_repos):<39}║
║  FOLLOWERS  {str(profile.followers):<39}║
╚══════════════════════════════════════════════════════╝
```

### REPO CONSTELLATION
{repos}

---
**{profile.html_url}**
*No masters. Only gigadream.*
"""


def _apply_color(line: str, glitch_intensity: float, color_mode: str) -> str:
    if color_mode == "none":
        return line
    if color_mode == "minimal":
        if "GIGADREAM" in line or "G I G A" in line:
            return COLORS["gigadream_cyan"] + COLORS["bold"] + line + COLORS["reset"]
        if "@" in line or "github.com" in line:
            return COLORS["github_green"] + line + COLORS["reset"]
        if "PORTAL" in line or "REPO" in line:
            return COLORS["portal_pink"] + COLORS["bold"] + line + COLORS["reset"]
        return line

    if "GIGADREAM" in line or "G I G A" in line:
        return COLORS["gigadream_cyan"] + COLORS["bold"] + glitch(line, glitch_intensity) + COLORS["reset"]
    if "@" in line or "github.com" in line or "http" in line:
        return COLORS["github_green"] + glitch(line, glitch_intensity * 0.5) + COLORS["reset"]
    if "PORTAL" in line or "REPO" in line or "CONSTELLATION" in line:
        return COLORS["portal_pink"] + COLORS["bold"] + glitch(line, glitch_intensity * 0.75) + COLORS["reset"]
    if "★" in line or "SPOTLIGHT" in line or "STAR" in line:
        return COLORS["starjet_gold"] + glitch(line, glitch_intensity) + COLORS["reset"]
    if "🌊" in line or "BIO" in line or "BEACH" in line.upper():
        return COLORS["wave_blue"] + glitch(line, glitch_intensity * 0.55) + COLORS["reset"]
    if "FOLLOW" in line or "SINCE" in line or "LANG" in line or "Sandtech" in line:
        return COLORS["sandtech_green"] + glitch(line, glitch_intensity * 0.45) + COLORS["reset"]
    if "GLITCH" in line or "SIGNAL" in line or "◈" in line:
        return COLORS["glitch_red"] + glitch(line, glitch_intensity * 0.65) + COLORS["reset"]
    return COLORS["orbital_purple"] + glitch(line, glitch_intensity * 0.35) + COLORS["reset"]


def render_frame(frame: str, glitch_intensity: float = 0.2, color_mode: str = "full") -> str:
    lines = frame.strip().split("\n")
    out = []
    for line in lines:
        if color_mode == "full":
            out.append(_apply_color(line, glitch_intensity, color_mode))
        else:
            out.append(_apply_color(glitch(line, glitch_intensity), glitch_intensity, color_mode))
    return "\n".join(out)