"""Demo with made-up sample data (no real links or metrics)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from miner import Candidate, Miner, score

samples = [
    Candidate(url="example://video-1", platform="facebook",
              title="She cleaned the office for 20 years...",
              duration_seconds=95, views=250_000, reactions=9_000,
              comments=1_200, shares=800, hours_old=20,
              page_followers=40_000),
    Candidate(url="example://video-2", platform="tiktok",
              title="He sold his father's watch for her gift",
              duration_seconds=120, views=80_000, reactions=4_000,
              comments=600, shares=300, hours_old=10,
              page_followers=5_000),
    Candidate(url="example://video-3", platform="youtube",  # excluded
              title="Wrong platform", duration_seconds=90),
    Candidate(url="example://video-4", platform="facebook",
              title="Metrics not confirmed yet", duration_seconds=75),
]

miner = Miner()
for c in miner.deliver(samples):
    views = c.views if c.views is not None else "not confirmed"
    print(f"[{score(c)}/10] {c.title} ({c.platform}, views: {views})")

miner.decide("example://video-1", approve=True)
print("\nApproved:", [c.title for c in miner.approved])
print("Still waiting:", [c.title for c in miner.waiting])
