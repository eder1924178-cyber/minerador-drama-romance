# Short Drama Miner

A small system I build and use every day to find short drama/romance
videos ("novelinhas") that are going viral, filter them, and decide
what to produce next for my own Facebook and TikTok pages.

## What it does

1. **Mining** — twice a day (09:00 and 19:00), it searches Facebook
   and TikTok for short vertical drama/romance videos (1–3 minutes,
   Portuguese, dialogue + subtitles).
2. **Filtering** — every candidate must pass my filter (see
   `docs/filter.md`): right niche, right format, no horror or heavy
   violence, easy to model (max 5 characters, 4 settings).
3. **Scoring** — each video gets a 0–10 potential score based on
   engagement (views, reactions, comments, shares), how recent it
   is, and whether a small page is performing above its normal level.
   If a number cannot be confirmed, it is marked "not confirmed" —
   the system never invents metrics.
4. **Approval** — I review 5 videos at a time in a mobile-first
   dashboard and tap Approve or Reject. Rejected videos never come
   back; approved ones go to a production queue.
5. **History / no repeats** — everything delivered, approved or
   rejected is recorded, so the same video is never shown twice.
6. **Analysis** — for each video it notes why it worked: hook,
   conflict, characters, emotion, twist, ending, and the call for
   comments/continuation. I model the structure with originality —
   never copy another creator's video, text or characters.

## Why I built it

I run short-video pages and needed a repeatable way to spot viral
formats early, learn from competitors, and keep a clean queue of
ideas instead of scrolling feeds by hand.

## How it runs today

- A mobile-first dashboard (white/light-blue, large touch targets,
  percentage progress bar while mining runs).
- Tabs: Waiting / Approved / Rejected-History / My Filter.
- Cards show cover, duration, platform, visible metrics, a short
  story summary, why it passed the filter, and its score.
- Automatic mining at 09:00 and 19:00, plus a "Mine now" button.

This repository is a clean, public version of the project logic:
the filter, the scoring, the queue and the history rules. Private
data (accounts, page IDs, links, history) stays out.

## Code

- `src/miner.py` — candidate model, filter checks, scoring, queue.
- `examples/sample_run.py` — small demo with made-up sample data.
- `docs/filter.md` — the approved mining filter.
- `docs/roadmap.md` — what I want to build next.

Run the demo:

```bash
python3 examples/sample_run.py
```

## Next steps

- Better duplicate detection (same story, different repost).
- Engagement scoring weighted by page size and video age.
- Posting queue with schedule and status tracking.
- Trend report: which hooks/themes are rising this week.
