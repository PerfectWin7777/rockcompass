"""Engine of the ``timeline`` tool: positions, graduations, years and label layout, no drawing."""

from __future__ import annotations

import calendar
import math
from dataclasses import dataclass
from datetime import date
from typing import Dict, List, Optional, Tuple

from ...words import date_words, word
from .schema import MONTHS, TimelineEvent, TimelineSpec

STEPS = (1, 2, 5, 10, 20, 25, 50, 100, 200, 250, 500, 1000, 2000, 2500, 5000, 10000, 20000, 25000, 50000)
LABEL_WIDTH = 3.2        # cm, widest label of an event
CHAR = 0.14              # cm, mean width of a character in footnotesize sans serif
LINE = 0.4               # cm, height of a line of label
MAX_TIERS = 4


def choose_step(span: float, width: float) -> int:
    """The smallest round step with at most 12 graduations, 1.3 cm apart at least."""
    for step in STEPS:
        if span / step <= 12 and step * width / span >= 1.3:
            return step
    return STEPS[-1]


def graduations(start: int, end: int, step: int) -> List[int]:
    first = math.ceil(start / step) * step
    return list(range(first, end + 1, step))


def year_text(year: float, era: str) -> str:
    """Plain text of a year: 1945, 500 BC, 500 BCE or -500."""
    y = int(year) if float(year).is_integer() else round(year, 2)
    if y >= 0:
        return f"{y:g}" if isinstance(y, float) else str(y)
    if era == "signed":
        return f"-{-y:g}"
    return f"{-y:g} {word('BC' if era == 'bc_ad' else 'BCE')}"


def years_between(a: float, b: float, era: str) -> float:
    """Years from a to b; there is no year 0 between 1 BC and AD 1 (except with signed years)."""
    d = b - a
    if era != "signed" and a < 0 < b:
        d -= 1
    return d


def event_year(e: TimelineEvent) -> float:
    """Position of the event in years: a date sits at its day (or month) of the year."""
    year, month, day = e.parts()
    if month is None:
        return float(year)
    if day is None:
        return year + (month - 0.5) / 12
    days = 366 if calendar.isleap(year) else 365
    return year + (date(year, month, day).timetuple().tm_yday - 0.5) / days


def event_date_text(e: TimelineEvent, era: str) -> str:
    year, month, day = e.parts()
    text = year_text(year, era)
    if month is None:
        return text
    if day is None:
        return f"{word(MONTHS[month - 1])} {text}"
    return f"{date_words(day, MONTHS[month - 1])} {text}"


def text_lines(text: str, width: float) -> int:
    return max(1, math.ceil(len(text) * CHAR / max(width - 0.1, 0.5)))


@dataclass
class EventBox:
    index: int                  # in the specification
    number: int                 # chronological number, from 1
    x: float                    # cm on the axis
    width: float
    height: float
    side: str = "below"
    tier: int = 0
    y: float = 0.0              # end of the stem, where the label starts


@dataclass
class PeriodBand:
    index: int
    number: int
    x0: float
    x1: float
    row: int = 0
    clipped_left: bool = False
    clipped_right: bool = False


@dataclass
class Layout:
    scale: float
    step: int
    ticks: List[int]
    periods: List[PeriodBand]
    rows: int
    events: List[EventBox]
    band_top: float


BAND_Y0 = 0.55
BAND_H = 1.0
BAND_GAP = 0.12


def layout(spec: TimelineSpec) -> Layout:
    span = spec.end - spec.start
    scale = spec.width / span
    step = spec.step or choose_step(span, spec.width)
    x = lambda year: (year - spec.start) * scale

    # Periods: stacked rows so that overlapping periods never cover each other
    order = sorted(range(len(spec.periods)), key=lambda i: (spec.periods[i].start, spec.periods[i].end))
    bands, row_ends = [], []
    for number, i in enumerate(order, 1):
        p = spec.periods[i]
        x0, x1 = max(0.0, x(p.start)), min(spec.width, x(p.end))
        row = next((r for r, end in enumerate(row_ends) if end <= x0 + 1e-9), len(row_ends))
        if row == len(row_ends):
            row_ends.append(x1)
        else:
            row_ends[row] = x1
        bands.append(PeriodBand(i, number, x0, x1, row, p.start < spec.start, p.end > spec.end))
    rows = len(row_ends)
    band_top = BAND_Y0 + rows * (BAND_H + BAND_GAP) - BAND_GAP if rows else 0.3

    # Events: chronological numbers, then a side and a tier free of the other labels
    events = sorted(range(len(spec.events)), key=lambda i: event_year(spec.events[i]))
    boxes: List[EventBox] = []
    show = spec.show
    for number, i in enumerate(events, 1):
        e = spec.events[i]
        texts = []
        if show.event_years:
            texts.append(event_date_text(e, spec.era))
        texts.append(e.title if show.event_titles else "_" * 14)
        if show.event_titles and e.subtitle:
            texts.append(e.subtitle)
        if not show.event_years and not show.event_titles:
            texts = ["(00)", "_" * 14]
        need = max(len(t) for t in texts) * CHAR + 0.25
        width = min(LABEL_WIDTH, max(1.5, need))
        lines = sum(text_lines(t, width) for t in texts)
        boxes.append(EventBox(i, number, x(event_year(e)), width, lines * LINE + 0.1))

    occupied: Dict[Tuple[str, int], List[Tuple[float, float]]] = {}

    def free(side: str, tier: int, box: EventBox, strict: bool) -> bool:
        a, b = box.x - box.width / 2, box.x + box.width / 2
        if not all(b + 0.15 <= c or a - 0.15 >= d for c, d in occupied.get((side, tier), [])):
            return False
        # strict: the stem crosses the tiers nearer the axis and must not cut their labels
        return not strict or all(not (c - 0.1 < box.x < d + 0.1)
                                 for k in range(tier) for c, d in occupied.get((side, k), []))

    def lowest(side: str, box: EventBox, strict: bool) -> Optional[int]:
        for tier in range(MAX_TIERS if strict else 4 * MAX_TIERS + len(boxes)):
            if free(side, tier, box, strict):
                return tier
        return None

    toggle = 0
    for box in boxes:
        e = spec.events[box.index]
        below, above = lowest("below", box, True), lowest("above", box, True)
        if e.position != "auto":
            side = e.position
        else:
            year = event_year(e)
            under_period = any(p.start <= year <= p.end for p in spec.periods)
            if below is None and above is None:
                side = "below"
            elif above is None or (below is not None and ((under_period and below <= 1) or below < above)):
                side = "below"
            elif below is None or above < below:
                side = "above"
            else:
                side = ("below", "above")[toggle % 2]
                toggle += 1
        tier = below if side == "below" else above
        if tier is None:
            # no tier keeps the stem clear: take the one whose stem passes behind the fewest labels
            def crossings(sd: str, t: int) -> int:
                return sum(1 for k in range(t) for c, d in occupied.get((sd, k), []) if c - 0.1 < box.x < d + 0.1)
            sides = [side] if e.position != "auto" else ["below", "above"]
            options = [(crossings(sd, t), t, sd) for sd in sides for t in [lowest(sd, box, False)]]
            _, tier, side = min(options)
        box.side, box.tier = side, tier
        occupied.setdefault((side, box.tier), []).append((box.x - box.width / 2, box.x + box.width / 2))
        for k in range(box.tier):           # its stem, which later labels nearer the axis must avoid
            occupied.setdefault((side, k), []).append((box.x - 0.02, box.x + 0.02))

    # Tier heights: the tallest label of each tier
    for side in ("below", "above"):
        tiers = sorted({b.tier for b in boxes if b.side == side})
        level = -0.9 if side == "below" else band_top + 0.45
        for t in tiers:
            members = [b for b in boxes if b.side == side and b.tier == t]
            for b in members:
                b.y = level
            tallest = max(b.height for b in members)
            level = level - tallest - 0.35 if side == "below" else level + tallest + 0.35
    return Layout(scale, step, graduations(spec.start, spec.end, step), bands, rows, boxes, band_top)


def facts(spec: TimelineSpec) -> Dict:
    lay = layout(spec)
    events = []
    by_number = sorted(lay.events, key=lambda b: b.number)
    for b in by_number:
        e = spec.events[b.index]
        events.append({"number": b.number, "title": e.title, "date": event_date_text(e, spec.era),
                       "year": round(event_year(e), 4)})
    intervals = []
    for a, b in zip(by_number, by_number[1:]):
        ya, yb = spec.events[a.index].parts()[0], spec.events[b.index].parts()[0]
        intervals.append({"from": a.number, "to": b.number, "years": years_between(ya, yb, spec.era)})
    periods = []
    for band in sorted(lay.periods, key=lambda p: p.number):
        p = spec.periods[band.index]
        periods.append({"number": band.number, "name": p.name, "start": year_text(p.start, spec.era),
                        "end": year_text(p.end, spec.era), "duration_years": years_between(p.start, p.end, spec.era)})
    out = {"axis": {"start": year_text(spec.start, spec.era), "end": year_text(spec.end, spec.era),
                    "step_years": lay.step, "cm_per_year": round(lay.scale, 5)},
           "events": events, "periods": periods}
    if intervals:
        out["years_between_events"] = intervals
    return out
