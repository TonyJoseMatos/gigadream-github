"""
GIGAHUB — GitHub API client (stdlib only).
Fetches live profile + repos for terminal transmission.
"""

import json
import ssl
import urllib.error
import urllib.request
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional

API_BASE = "https://api.github.com"
USER_AGENT = "gigadream-github/0.1.0 (+https://github.com/TonyJoseMatos/gigadream-github)"


@dataclass
class RepoInfo:
    name: str
    description: str
    language: str
    stars: int
    url: str
    updated: str


@dataclass
class ProfileData:
    login: str
    name: str
    bio: str
    location: str
    company: str
    blog: str
    twitter: str
    public_repos: int
    followers: int
    following: int
    created_at: str
    html_url: str
    repos: List[RepoInfo] = field(default_factory=list)
    cached: bool = False


def _request(url: str, token: Optional[str] = None) -> Any:
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": USER_AGENT,
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"

    req = urllib.request.Request(url, headers=headers)
    ctx = ssl.create_default_context()
    with urllib.request.urlopen(req, timeout=12, context=ctx) as resp:
        return json.loads(resp.read().decode("utf-8"))


def _parse_repo(raw: Dict[str, Any]) -> RepoInfo:
    desc = (raw.get("description") or "No description").strip()
    if len(desc) > 52:
        desc = desc[:49] + "..."
    lang = raw.get("language") or "—"
    updated = (raw.get("updated_at") or "")[:10]
    return RepoInfo(
        name=raw.get("name", "unknown"),
        description=desc,
        language=lang,
        stars=raw.get("stargazers_count", 0),
        url=raw.get("html_url", ""),
        updated=updated,
    )


def _fallback_profile(username: str) -> ProfileData:
    return ProfileData(
        login=username,
        name="gigadream",
        bio="Prime Waveform Modifier of the Beachpunk Gigadream",
        location="TERRA II",
        company="gigadream",
        blog="https://tonyjmatos.com/gigadream",
        twitter="tonyjmatos",
        public_repos=4,
        followers=0,
        following=0,
        created_at="2023-08-05",
        html_url=f"https://github.com/{username}",
        repos=[
            RepoInfo("gigadream-portal37", "Terminal ASCII Engine", "Python", 0, "", "2026-07-08"),
            RepoInfo("gigadream", "Reels", "Python", 0, "", "2026-06-17"),
        ],
        cached=True,
    )


def fetch_profile(username: str, token: Optional[str] = None, repo_limit: int = 8) -> ProfileData:
    """Fetch GitHub profile and top repos. Falls back to baked data on network failure."""
    try:
        user = _request(f"{API_BASE}/users/{username}", token)
        repos_raw = _request(
            f"{API_BASE}/users/{username}/repos?per_page={repo_limit}&sort=updated",
            token,
        )
        repos = [_parse_repo(r) for r in repos_raw if not r.get("fork", False)]
        repos.sort(key=lambda r: r.updated, reverse=True)

        return ProfileData(
            login=user.get("login", username),
            name=user.get("name") or username,
            bio=(user.get("bio") or "No bio yet — the portal awaits.").strip(),
            location=user.get("location") or "Unknown orbit",
            company=user.get("company") or "—",
            blog=user.get("blog") or "",
            twitter=user.get("twitter_username") or "",
            public_repos=user.get("public_repos", len(repos)),
            followers=user.get("followers", 0),
            following=user.get("following", 0),
            created_at=(user.get("created_at") or "")[:10],
            html_url=user.get("html_url", f"https://github.com/{username}"),
            repos=repos[:repo_limit],
            cached=False,
        )
    except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError, json.JSONDecodeError, OSError):
        profile = _fallback_profile(username)
        profile.login = username
        profile.html_url = f"https://github.com/{username}"
        return profile