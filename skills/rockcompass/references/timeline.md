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
