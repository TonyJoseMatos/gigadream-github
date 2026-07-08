# GIGADREAM // GITHUB PORTAL

**Live GitHub Profile Transmission • Terminal ASCII Engine**

*Same Gigadream soul. Your repos in orbit. PORTAL open.*

---

## What It Is

A polished CLI that pulls your **live GitHub profile** and animates it in four transmission modes — built in the same beachpunk Gigadream style as [gigadream-portal37](https://github.com/TonyJoseMatos/gigadream-portal37).

- **Live sync** from GitHub API (stdlib only, zero deps)
- **Four modes**: transmission, glitch, static, portal
- **Repo vortex** generative animation
- **Typewriter README card** export
- Optional sound layer

Built by **Tony Jose Matos** (@TonyJMatos)  
LABL Design • The Diamond Riot

---

## Installation

```bash
git clone https://github.com/TonyJoseMatos/gigadream-github.git
cd gigadream-github
pip install -e .

# With sound
pip install -e ".[sound]"
```

---

## Usage

```bash
# Your profile (defaults to TonyJoseMatos)
gigahub

# Any GitHub user
gigahub --user TonyJoseMatos

# Interactive mode picker
gigahub --pick

# Repo vortex with sound
gigahub --mode portal --sound --duration 15

# Glitch storm
gigahub --mode glitch --intensity 0.6

# Static README card reveal
gigahub --mode static --export
```

**Aliases:** `gigadream-github` works the same as `gigahub`.

---

## Four Modes

| Mode | Vibe |
|------|------|
| `transmission` | Cinematic profile frames — identity, bio, repos, stats, spotlight |
| `glitch` | Chromatic repo scramble, then resolves into transmission |
| `static` | Typewriter README card reveal |
| `portal` | Generative repo vortex with commit rain |

---

## License

MIT — No masters. Only gigadream.