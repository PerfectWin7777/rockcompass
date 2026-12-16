# `building_plan`: floor plans and foundation plans, with their quantities

Draws the plan of a single-storey building from its rooms and openings, as in
a building drawing or quantity surveying course. Rooms are rectangles given by
the axes of their walls, in metres; the tool finds which walls are exterior
walls and which are partitions, draws the walls cut by the plan, the doors
with their swing, the windows, the room names and floor areas, and the
chained dimensions at the wall axes. A foundation plan shows the strip
footings under every wall.

The tool also computes the floor area of every room, the total and the gross
floor area, the lengths of the walls, the wall areas net of the openings and,
for a foundation plan, the concrete of the footings. A statement, its figure
and its solution come from the same numbers.

## Specification

```json
{
  "rooms": [
    {"name": "Living room", "x0": 0, "y0": 0, "x1": 5, "y1": 4},
    {"name": "Kitchen", "x0": 5, "y0": 0, "x1": 8, "y1": 4}
  ],
  "openings": [
    {"room": "Living room", "side": "south", "position": 1.8, "width": 0.9},
    {"room": "Kitchen", "side": "east", "position": 1.4, "width": 1.2, "type": "window"}
  ]
}
```

| Field | Meaning | Default |
|---|---|---|
| `rooms` | 1 to 16 rooms `{"name", "x0", "y0", "x1", "y1"}`: the axes of the west, south, east and north walls, in m. y points north, to the top of the sheet. Two neighbouring rooms share an axis line. | required |
| `openings` | doors and windows, see below | none |
| `figure` | `plan` (floor plan) or `foundations` (foundation plan) | `plan` |
| `exterior_wall`, `interior_wall` | thickness of the exterior walls and of the partitions, m | 0.20, 0.15 |
| `wall_height` | storey height, m, for the wall areas | 3.0 |
| `footing_width`, `footing_depth` | strip footings of a foundation plan, m | 0.60, 0.30 |
| `show` | `dimensions`, `room_names`, `areas`, `opening_widths`, `north` | all `true` but `opening_widths` |
| `title` | title over the plan; default "Floor plan" or "Foundation plan" | none |
| `decimal_sign` | `"."` or `","` | `"."` |

An opening is `{"room", "side", "position", "width", "type", "hinge",
"opens_inside", "sill", "height"}`:

| Field | Meaning | Default |
|---|---|---|
| `room`, `side` | the room and its side that carries the opening: `north`, `south`, `east` or `west` | required |
| `position` | distance, along the wall axis, from the room's left corner (north and south sides) or bottom corner (east and west sides) to the edge of the opening, m | required |
| `width` | opening width, m | required |
| `type` | `door`, `window` or `french_window` (a glazed door) | `door` |
| `hinge` | the end of the opening that carries the door: `left` (the end nearer the room's left or bottom corner) or `right` | `left` |
| `opens_inside` | the door opens into the room that carries it | `true` |
| `height`, `sill` | height of the opening for the quantities, and sill height of a window | 2.10 door, 1.20 window, 2.20 french window; sill 1.0 |

A door or a french window wider than 1.20 m gets two leaves. An opening on a
partition belongs to one of the two rooms only.

Accepted aliases: `nord`, `sud`, `est`, `ouest`, `top`, `bottom`, `left`,
`right` for the sides; `porte`, `fenetre`, `porte_fenetre`, `patio_door` for
the types; `gauche`, `droite` for the hinge; `fondations`, `foundation_plan`
for the figure.

## The figure

- The walls cut by the plan are filled in grey, the partitions thinner than
  the exterior walls; the corners and junctions are closed.
- A door is drawn open at a right angle, with the dashed arc of its swing; a
  window shows its frame and its glass.
- Room names and floor areas (measured between the inside faces of the walls)
  are written in each room.
- The chained dimensions run at the wall axes under the plan and on its left,
  with the overall dimensions, outside to outside, beyond them.
- On a foundation plan the walls are lighter, the outline of the strip
  footings is dashed (hidden lines) and a leader gives their section; the
  openings are not drawn.
- The scale is the largest standard one at which the plan fits; a north arrow
  stands at the top right.

## Facts

For the specification above, with `"figure": "foundations"`:

```json
{
  "unit": "m",
  "rooms": {
    "Living room": {"inner_dimensions_m": [4.83, 3.8], "area_m2": 18.34},
    "Kitchen": {"inner_dimensions_m": [2.83, 3.8], "area_m2": 10.73}
  },
  "total_floor_area_m2": 29.07,
  "gross_floor_area_m2": 34.44,
  "overall_dimensions_m": [8.2, 4.2],
  "exterior_walls_length_m": 24.0,
  "partitions_length_m": 4.0,
  "openings": {"door": 1, "window": 1},
  "walls": {"height_m": 3.0, "gross_area_m2": 84.0, "openings_area_m2": 3.33, "net_area_m2": 80.67},
  "foundations": {"footings_length_m": 28.0, "width_m": 0.6, "depth_m": 0.3, "concrete_m3": 5.04,
                  "note": "volumes on the length measured at the wall axes"}
}
```

- A room's inside faces are half a wall thickness inside its axes; a side that
  is partly an exterior wall takes the exterior thickness along its whole
  length.
- `gross_floor_area_m2` is the area outside the exterior walls.
- Wall lengths are measured at the axes, each wall counted once; the wall
  areas are these lengths times `wall_height`, less the openings.
- The footing concrete is the length at the axes times the footing section.

## Checks

- Rooms are at least 0.80 m by 0.80 m, have unique names and do not overlap.
- An opening lies on its wall, at least 0.10 m from each corner, and two
  openings on one wall do not overlap, even when given from the two rooms of
  a partition.
- The partitions are not thicker than the exterior walls.

## Rules

- Never write an area or a length by hand: quote the facts.
- For a statement, set `"areas": false` (and `"opening_widths": true` when the
  student needs the widths), then give the solution from the facts.

## Examples

- `two_bedroom_house`: a five-room house with its doors and windows.
- `foundation_plan`: the same house, its strip footings.
- `l_shaped_statement_comma`: an L-shaped flat without its areas, a double
  french window, the widths of the openings and a decimal comma.
