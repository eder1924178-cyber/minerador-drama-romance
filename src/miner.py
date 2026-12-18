"""Core logic of the Short Drama Miner.

Pipeline: candidate -> filter -> score -> approval queue -> history.
No network code here on purpose: collectors feed Candidate objects in,
and the dashboard reads the queue out. Metrics that cannot be
confirmed stay as None and are shown as "not confirmed".
"""
from dataclasses import dataclass, field
from typing import Optional

ALLOWED_PLATFORMS = {"facebook", "tiktok"}  # YouTube/Instagram excluded
MIN_SECONDS, MAX_SECONDS = 60, 180
MAX_CHARACTERS, MAX_SETTINGS = 5, 4
BLOCKED_THEMES = {"horror", "heavy_violence"}


@dataclass
class Candidate:
    url: str
    platform: str
    title: str
    duration_seconds: int
    language: str = "pt"
    vertical: bool = True
    has_dialogue: bool = True
    has_subtitles: bool = True
    themes: set = field(default_factory=set)
    characters: int = 2
    settings: int = 1
    # Metrics: None means "not confirmed" - never invent numbers.
    views: Optional[int] = None
    reactions: Optional[int] = None
    comments: Optional[int] = None
    shares: Optional[int] = None
    hours_old: Optional[float] = None
    page_followers: Optional[int] = None


def passes_filter(c: Candidate) -> tuple[bool, list[str]]:
    """Return (ok, reasons). Reasons explain a rejection to the user."""
    reasons = []
    if c.platform not in ALLOWED_PLATFORMS:
        reasons.append(f"platform not allowed: {c.platform}")
    if not (MIN_SECONDS <= c.duration_seconds <= MAX_SECONDS):
        reasons.append("duration outside 1-3 minutes")
    if not c.vertical:
        reasons.append("not vertical")
    if c.language != "pt":
        reasons.append("not Portuguese")
    if not (c.has_dialogue and c.has_subtitles):
        reasons.append("needs dialogue and subtitles")
    if c.themes & BLOCKED_THEMES:
        reasons.append("blocked theme")
    if c.characters > MAX_CHARACTERS or c.settings > MAX_SETTINGS:
        reasons.append("too complex to model")
    return (not reasons), reasons


def score(c: Candidate) -> float:
    """0-10 potential score. Unknown metrics contribute nothing."""
    points = 0.0
    if c.views:
        points += min(c.views / 100_000, 3.0)          # reach, capped
    engagement = sum(v or 0 for v in (c.reactions, c.comments, c.shares))
    if c.views:
        points += min(engagement / c.views * 100, 3.0)  # engagement rate
    if c.hours_old is not None and c.hours_old <= 48:
        points += 2.0                                    # recent / rising
    if c.views and c.page_followers:
        # Small page performing above its normal level.
        points += min(c.views / max(c.page_followers, 1), 2.0)
    return round(min(points, 10.0), 1)


class Miner:
    """Approval queue with history, so nothing is ever shown twice."""

    def __init__(self):
        self.waiting: list[Candidate] = []
        self.approved: list[Candidate] = []
        self.rejected: list[Candidate] = []
        self._seen: set[str] = set()

    def deliver(self, candidates: list[Candidate], limit: int = 5) -> list[Candidate]:
        """Filter, drop repeats, sort by score, deliver up to `limit`.

        Weak videos are never used to fill the quota: if fewer pass,
        fewer are delivered.
        """
        fresh = []
        for c in candidates:
            if c.url in self._seen:
                continue
            ok, _ = passes_filter(c)
            if ok:
                fresh.append(c)
        fresh.sort(key=score, reverse=True)
        batch = fresh[:limit]
        for c in batch:
            self._seen.add(c.url)
            self.waiting.append(c)
        return batch

    def decide(self, url: str, approve: bool) -> None:
        for c in list(self.waiting):
            if c.url == url:
                self.waiting.remove(c)
                (self.approved if approve else self.rejected).append(c)
                return
        raise KeyError(f"not in waiting queue: {url}")
