# `timeline`: history timelines

Draws a timeline as in a history lesson or exam: an axis of years with its
graduations, periods as coloured bands over the axis, and events as pins
with their date and title. Everything is placed to scale by the tool: the
step of the graduations, the rows of overlapping periods, and the side and
level of each label so that no two labels overlap and no stem cuts a label.

Years before the common era are negative numbers (`-753` is 753 BC). An
event can be given by its year or by an exact date (`"1945-05-08"`), placed at
that day of the year and written "8 May 1945".

With `"statement": true` the same timeline becomes an exercise: events and
periods are numbered in chronological order, and their titles, dates and
names are left blank for the student. The facts give the answers.

## Specification

```json
{"title": "Ancient Rome", "start": -800, "end": 600,
 "periods": [{"name": "Republic", "start": -509, "end": -27}],
 "events": [{"year": -44, "title": "Caesar assassinated"}, {"year": 313, "title": "Edict of Milan"}]}
```

| Field | Meaning | Default |
|---|---|---|
| `start`, `end` | first and last year of the axis | required |
| `step` | years between two graduations | chosen: a round step, 12 graduations at most |
| `periods` | up to 12 periods (see below) | none |
| `events` | up to 24 events (see below) | none |
| `era` | how years before the common era are written: `bc_ad` (500 BC), `bce_ce` (500 BCE) or `signed` (-500) | `bc_ad` |
| `statement` | numbered blanks instead of titles, dates and period names | `false` |
| `show` | `event_titles`, `event_years`, `period_names`, `period_years`, `graduations` | all `true` |
| `title` | title over the timeline | none |
| `width` | length of the axis, cm (8 to 24) | 16 |

A period: `name`, `start`, `end` and an optional `color`. Periods that
overlap are drawn on separate rows. A period that begins before the axis or
ends after it is cut at the edge and marked with an arrow. When a name does
not fit in its band, the band carries a number and the name goes in a legend
under the timeline.

An event: `year` or `date` (`YYYY`, `YYYY-MM` or `YYYY-MM-DD`), `title`, an
optional `subtitle` (in italics), `position` (`above`, `below` or `auto`)
and an optional `color`. With `auto` the tool keeps labels away from the
periods when it can and picks the side and level with room.

Colours: `blue`, `red`, `green`, `orange`, `purple`, `teal`, `brown`,
`gray`, `olive`, `cyan`, `magenta`, `black`. Periods take the colours of the
palette in turn; events are red by default.

The specification is rejected when the axis ends before it starts, an event
lies outside the axis, a period lies wholly outside it or ends before it
starts, a date does not exist, or there are too many events or periods.

### Language and decimal sign

`"language": "fr"`, at the top of the specification, writes the words of the
figure in French and its numbers with a comma; `"en"` is the default.
`"decimal_sign"` (`"."` or `","`) chooses the sign alone.

## Facts

| Fact | Meaning |
|---|---|
| `axis` | first and last year, step of the graduations, cm per year |
| `events` | in chronological order: number, title, date as written, position in years |
| `periods` | in order: number, name, first and last year, duration in years |
| `years_between_events` | years from each event to the next |

Durations and intervals follow the historians' count: there is no year 0, so
from 1 BC to AD 1 is one year. With `"era": "signed"` the years are counted
as plain numbers.

## Examples

A statement on ancient Rome, numbered for the questions:

```json
{"title": "Ancient Rome", "start": -800, "end": 600, "statement": true,
 "periods": [{"name": "Kingdom", "start": -753, "end": -509}, {"name": "Republic", "start": -509, "end": -27},
             {"name": "Empire", "start": -27, "end": 476}],
 "events": [{"year": -753, "title": "Founding of Rome"}, {"year": -44, "title": "Caesar assassinated"},
            {"year": 476, "title": "Fall of the Western Empire"}]}
```

Exact dates, with the titles left for the student:

```json
{"title": "Independence in Africa", "start": 1950, "end": 1970, "step": 2, "show": {"event_titles": false},
 "events": [{"date": "1957-03-06", "title": "Independence of Ghana"},
            {"date": "1960-01-01", "title": "Independence of Cameroon"}]}
```

## Complete example and appearance

**Required:** `start` and `end`, then `periods` and `events`. Everything else has a
default.

```json
{
  "title": "Ancient Rome", "start": -800, "end": 600,
  "periods": [
    {"name": "Kingdom", "start": -753, "end": -509, "color": "brown"},
    {"name": "Republic", "start": -509, "end": -27, "color": "blue"},
    {"name": "Empire", "start": -27, "end": 476, "color": "purple"}
  ],
  "events": [
    {"year": -753, "title": "Founding of Rome", "subtitle": "according to legend", "position": "auto"},
    {"year": -509, "title": "Last king expelled"},
    {"year": -264, "title": "First Punic War begins"},
    {"year": -44, "title": "Caesar assassinated"},
    {"year": -27, "title": "Augustus, first emperor"},
    {"year": 313, "title": "Edict of Milan"},
    {"year": 476, "title": "Fall of the Western Empire"}
  ],
  "era": "bc_ad", "statement": false,
  "show": {
    "event_titles": true, "event_years": true, "period_names": true, "period_years": true,
    "graduations": true
  },
  "width": 16,
  "style": {
    "kingdom": {"fill": "brown!35"},
    "republic": {"fill": "blue!25"},
    "empire": {"fill": "violet!30"},
    "period_labels": {"bold": true, "color": "black"},
    "events": {"color": "gray!50!black"},
    "event_4": {"color": "red!80!black"},
    "event_years": {"bold": true}, "stems": {"line": "dotted"}, "time_arrow": {"width": 1.6},
    "title": {"size": 14, "bold": true}
  }
}
```

- **Direction and place:** time goes to the right; `position` puts an event above or
  below the ribbon.
- **Show or hide:** `show` turns off the titles, the years or the graduations;
  `"event_3": false`, `"kingdom": false` hides one element.
- **Look:** each name takes a colour, `false`, or `color`, `fill`, `width`, `line`,
  `size`, `label`, `write`, `position`... `rc.elements("timeline", spec)` lists the
  names of a figure.
- **Names:** `period_names`, `period_years`, `ribbon`, `time_arrow`, `ticks`,
  `graduations`, `year_800_bce`, `year_600_bce`, `events`, `event_1`,
  `founding_of_rome`, `event_2`, `last_king_expelled`, `first_punic_war_begins`,
  `caesar_assassinated`, `augustus_first_emperor`, `edict_of_milan`,
  `fall_of_the_western_empire`, `stems`, `periods`, `kingdom`, `republic`, `empire`,
  `period_labels`, `pins`, `title`...
