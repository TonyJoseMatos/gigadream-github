"""GIGAHUB Sound Engine — terminal bell vibes (zero deps)."""

import random
import sys
import time

try:
    import simpleaudio  # noqa: F401
    HAS_SIMPLEAUDIO = True
except ImportError:
    HAS_SIMPLEAUDIO = False


def _bell():
    sys.stdout.write("\a")
    sys.stdout.flush()


def _beep_sequence(pattern: str, intensity: float = 0.6, duration: float = 4.0):
    start = time.time()
    if pattern == "slow_roll":
        delays = [0.45, 0.55, 0.65, 0.5, 0.7]
        count = 0
        while time.time() - start < duration and count < 18:
            _bell()
            time.sleep(random.choice(delays) * (1.1 - intensity * 0.4))
            count += 1
    elif pattern == "long_tone":
        while time.time() - start < duration:
            for _ in range(random.randint(2, 4)):
                _bell()
                time.sleep(0.08)
            time.sleep(random.uniform(0.6, 1.1) * (1.0 - intensity * 0.3))
    elif pattern == "fast_ascend":
        while time.time() - start < duration:
            for i in range(random.randint(3, 7)):
                _bell()
                time.sleep(0.035 + i * 0.008)
            time.sleep(random.uniform(0.15, 0.35))
    elif pattern == "swirl_whoosh":
        while time.time() - start < duration:
            steps = random.randint(4, 9)
            for i in range(steps):
                _bell()
                time.sleep((0.04 + abs(i - steps / 2) * 0.015) * (0.7 + intensity * 0.6))
            time.sleep(random.uniform(0.25, 0.55))


def play_sequence(vibe: str = "portal", intensity: float = 0.6, duration: float = 4.0):
    patterns = {
        "beach": "slow_roll",
        "orbital": "long_tone",
        "starjet": "fast_ascend",
        "portal": "swirl_whoosh",
        "commit": "fast_ascend",
    }
    _beep_sequence(patterns.get(vibe, "swirl_whoosh"), intensity, duration)


def play_ambient_layer(vibes=None, total_duration: float = 11.0):
    vibes = vibes or ["beach", "orbital", "commit"]
    start = time.time()
    idx = 0
    while time.time() - start < total_duration:
        play_sequence(vibes[idx % len(vibes)], 0.45 + random.random() * 0.25, 1.6)
        time.sleep(0.55)
        idx += 1