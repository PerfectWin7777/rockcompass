"""Geometrical optics of the ``optics`` tool, in pure Python.

Lenses and spherical mirrors are treated in the paraxial (Gauss) approximation:
a thin lens of image focal length f' turns a ray that meets it at height y with
slope u into a ray of slope u - y / f', and the conjugation formula
1/OA' - 1/OA = 1/f' gives the images. Plane boundaries and prisms use the exact
law of refraction n1 sin i1 = n2 sin i2.

Lengths are in the units of the specification. The axis runs from left to
right, in the direction of the light.
"""

import math
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Tuple

from . import schema as s

EPS = 1e-9
Point = Tuple[float, float]


class OpticsError(ValueError):
    pass


def _r(x: Optional[float], digits: int = 6) -> Optional[float]:
    if x is None:
        return None
    value = round(float(x), digits)
    return 0.0 if value == 0 else value


def deg(x: float) -> float:
    return math.degrees(x)


def rad(x: float) -> float:
    return math.radians(x)


def vergence_factor(unit: str) -> Optional[float]:
    """Factor turning 1/f' in the given unit into dioptres (1/m)."""
    return {"m": 1.0, "dm": 10.0, "cm": 100.0, "mm": 1000.0}.get(unit.strip().lower())


# ======================================================================= lenses
@dataclass
class Conjugate:
    """An object or an image: a point (x, h) or a direction at infinity (slope)."""

    x: Optional[float] = None
    h: Optional[float] = None
    slope: Optional[float] = None    # at infinity: slope of the rays coming from (or going to) it

    @property
    def at_infinity(self) -> bool:
        return self.x is None


@dataclass
class Stage:
    lens: s.Lens
    f: float                       # signed image focal length f'
    obj: Conjugate
    img: Conjugate
    magnification: Optional[float] = None


@dataclass
class Ray:
    name: str
    color: str
    points: List[Point]                       # the physical path, solid
    virtual: List[Tuple[Point, Point]] = field(default_factory=list)   # dashed extensions
    hits: List[Point] = field(default_factory=list)   # where it meets each lens


@dataclass
class LensSystem:
    stages: List[Stage]
    rays: List[Ray]
    x_range: Tuple[float, float]
    y_range: Tuple[float, float]
    facts: Dict[str, Any]


def image_through(lens_x: float, f: float, obj: Conjugate) -> Conjugate:
    if obj.at_infinity:
        return Conjugate(x=lens_x + f, h=f * obj.slope)
    p = obj.x - lens_x
    if abs(p) < EPS:
        return Conjugate(x=lens_x, h=obj.h)
    if abs(p + f) < 1e-9 * max(1.0, abs(f)):
        return Conjugate(slope=obj.h / p)
    q = p * f / (p + f)
    return Conjugate(x=lens_x + q, h=obj.h * q / p)


def solve_lenses(scene: s.LensesScene, config: s.OpticsConfig) -> LensSystem:
    stages: List[Stage] = []
    if scene.object is not None:
        current = Conjugate(x=scene.object.at, h=scene.object.height)
    else:
        current = Conjugate(slope=-math.tan(rad(scene.source_at_infinity.angle)))
    for lens in scene.lenses:
        f = lens.focal_length if lens.kind == "converging" else -lens.focal_length
        if current.at_infinity and stages and stages[-1].img.at_infinity:
            pass
        img = image_through(lens.at, f, current)
        mag = None
        if not current.at_infinity and not img.at_infinity:
            p = current.x - lens.at
            mag = (img.x - lens.at) / p if abs(p) > EPS else 1.0
        stages.append(Stage(lens, f, current, img, mag))
        current = img

    # --- extent of the bench
    xs = [lens.at for lens in scene.lenses]
    for st in stages:
        xs += [st.lens.at - st.f, st.lens.at + st.f]
        if st.lens.show_double_foci:
            xs += [st.lens.at - 2 * st.f, st.lens.at + 2 * st.f]
    if scene.object is not None:
        xs.append(scene.object.at)
    finite_images = [st.img for st in stages if not st.img.at_infinity]
    span = max(xs) - min(xs) or 4.0
    for im in finite_images:
        if abs(im.x - xs[0]) < 6 * span:          # a far image would squash the figure
            xs.append(im.x)
    x0, x1 = min(xs), max(xs)
    margin = 0.12 * (x1 - x0) + 0.5
    x_lo, x_hi = (config.x_range if config.x_range else (x0 - margin, x1 + margin))

    rays = trace_rays(scene, stages, (x_lo, x_hi))

    heights = [0.0]
    if scene.object is not None:
        heights.append(scene.object.height)
    for im in finite_images:
        if x_lo - 1e-9 <= im.x <= x_hi + 1e-9:
            heights.append(im.h)
    if not scene.exercise_mode:
        for ray in rays:
            heights += [p[1] for p in ray.points if x_lo - 1e-9 <= p[0] <= x_hi + 1e-9]
    lens_heights = [lens.height / 2 for lens in scene.lenses if lens.height]
    top = max(max(abs(h) for h in heights), max(lens_heights, default=0.0), 1.0)
    y_lo, y_hi = config.y_range if config.y_range else (-1.15 * top, 1.15 * top)
    return LensSystem(stages, rays, (x_lo, x_hi), (y_lo, y_hi), lens_facts(scene, config, stages))


def trace_rays(scene: s.LensesScene, stages: List[Stage], x_range: Tuple[float, float]) -> List[Ray]:
    if scene.exercise_mode:
        return []
    opts = scene.rays
    first = scene.lenses[0]
    f1 = stages[0].f
    starts: List[Tuple[str, str, float, float, float]] = []   # name, colour, x, y, slope
    colors = dict(zip(("parallel", "center", "focus"), opts.colors))
    if scene.object is not None:
        xa, h = scene.object.at, scene.object.height
        if opts.parallel:
            starts.append(("parallel", colors["parallel"], xa, h, 0.0))
        if opts.center:
            starts.append(("center", colors["center"], xa, h, -h / (first.at - xa)))
        x_f = first.at - f1
        if opts.focus and abs(x_f - xa) > EPS:
            starts.append(("focus", colors["focus"], xa, h, -h / (x_f - xa)))
    else:
        u = -math.tan(rad(scene.source_at_infinity.angle))
        for name, y_lens in (("parallel", -u * f1), ("center", 0.0), ("focus", u * f1)):
            if getattr(opts, name):
                x_start = x_range[0]
                starts.append((name, colors[name], x_start, y_lens - u * (first.at - x_start), u))

    rays = []
    for name, color, x, y, u in starts:
        ray = Ray(name, color, [(x, y)])
        for k, st in enumerate(stages):
            xl = st.lens.at
            y_hit = y + u * (xl - x)
            ray.points.append((xl, y_hit))
            ray.hits.append((xl, y_hit))
            u = u - y_hit / st.f
            x, y = xl, y_hit
            img = st.img
            nxt = stages[k + 1].lens.at if k + 1 < len(stages) else None
            if not img.at_infinity:
                if img.x < xl - EPS:
                    x_e, y_e = img.x, img.h
                    if name == "parallel" and k == 0 and st.f < 0 and xl + st.f < img.x and abs(img.x - xl) > EPS:
                        x_e = xl + st.f                                     # the back-extension passes F'
                        y_e = y_hit + (img.h - y_hit) * (x_e - xl) / (img.x - xl)
                    ray.virtual.append(((xl, y_hit), (x_e, y_e)))           # virtual image: traced back
                elif nxt is not None and img.x > nxt + EPS:
                    y_next = y + u * (nxt - x)
                    ray.virtual.append(((nxt, y_next), (img.x, img.h)))      # virtual object for the next lens
        # beyond the last lens
        last = stages[-1].img
        x_end = x_range[1]
        if not last.at_infinity and last.x > x + EPS:
            x_end = max(x_end, last.x + 0.08 * (x_range[1] - x_range[0]))
        if scene.object is not None and abs(u) > EPS:
            sizes = [abs(scene.object.height)] + [abs(p[1]) for p in ray.hits]
            sizes += [abs(st.img.h) for st in stages if not st.img.at_infinity]
            cap = 1.5 * max(sizes)
            y_end = y + u * (x_end - x)
            if abs(y_end) > cap and abs(y) < cap:
                x_end = x + ((cap if u > 0 else -cap) - y) / u
        ray.points.append((x_end, y + u * (x_end - x)))
        rays.append(ray)
    return rays


def _conj_facts(c: Conjugate, lens_x: float, image: bool) -> Dict[str, Any]:
    if c.at_infinity:
        # seen under this angle: positive when the top of the source (or image) is above the axis
        return {"at_infinity": True, "angle_deg": _r(deg(math.atan(-c.slope)))}
    d = c.x - lens_x
    out = {"position": _r(c.x), "height": _r(c.h), ("OA'" if image else "OA"): _r(d)}
    out["real"] = d > EPS if image else d < -EPS
    return out


def lens_facts(scene: s.LensesScene, config: s.OpticsConfig, stages: List[Stage]) -> Dict[str, Any]:
    factor = vergence_factor(config.unit)
    lenses = {}
    total = 1.0
    for st in stages:
        entry = {
            "kind": st.lens.kind, "focal_length": _r(st.f), "O": _r(st.lens.at),
            "F": _r(st.lens.at - st.f), "F'": _r(st.lens.at + st.f),
            "object": _conj_facts(st.obj, st.lens.at, False), "image": _conj_facts(st.img, st.lens.at, True),
        }
        if factor:
            entry["vergence_dioptres"] = _r(factor / st.f)
        if st.magnification is not None:
            entry["magnification"] = _r(st.magnification)
            total *= st.magnification
        lenses[st.lens.id] = entry
    out: Dict[str, Any] = {"unit": config.unit, "lenses": lenses}
    first, last = stages[0], stages[-1]
    system: Dict[str, Any] = {"final_image": _conj_facts(last.img, last.lens.at, True)}
    if all(st.magnification is not None for st in stages):
        system["magnification"] = _r(total)
    if first.obj.at_infinity and last.img.at_infinity:
        a, b = first.obj.slope, last.img.slope
        system["afocal"] = True
        # paraxial angular magnification tan(alpha') / tan(alpha), -f1'/f2' for a telescope
        system["angular_magnification"] = _r(b / a) if abs(a) > EPS else None
    if len(stages) > 1:
        out["system"] = system
    return out


# ======================================================================= mirror
@dataclass
class MirrorSolution:
    f: Optional[float]               # signed: > 0 concave, < 0 convex, None plane
    image: Conjugate
    rays: List[Ray]
    x_range: Tuple[float, float]
    y_range: Tuple[float, float]
    facts: Dict[str, Any]


def solve_mirror(scene: s.MirrorScene, config: s.OpticsConfig) -> MirrorSolution:
    xs_, xa, h = scene.at, scene.object.at, scene.object.height
    p = xs_ - xa
    if scene.kind == "plane":
        f = None
        img = Conjugate(x=xs_ + p, h=h)
        mag = 1.0
    else:
        f = scene.focal_length if scene.kind == "concave" else -scene.focal_length
        if abs(p - f) < 1e-9 * max(1.0, abs(f)):
            img = Conjugate(slope=-h / p)      # reflected rays leave parallel to (-p, -h)
            mag = None
        else:
            q = p * f / (p - f)
            img = Conjugate(x=xs_ - q, h=-q / p * h)
            mag = -q / p
    xs = [xa, xs_]
    if f is not None:
        xs += [xs_ - f, xs_ - 2 * f]
    if not img.at_infinity and abs(img.x - xs_) < 8 * max(p, abs(f or 0)):
        xs.append(img.x)
    x0, x1 = min(xs), max(xs)
    margin = 0.12 * (x1 - x0) + 0.5
    x_range = config.x_range or (x0 - margin, x1 + margin)

    rays = [] if scene.exercise_mode else mirror_rays(scene, f, img, x_range)
    heights = [h, 1.0] + ([img.h] if not img.at_infinity else [])
    for ray in rays:
        heights += [pt[1] for pt in ray.points]
    if scene.height:
        heights.append(scene.height / 2)
    top = max(abs(y) for y in heights)
    y_range = config.y_range or (-1.15 * top, 1.15 * top)

    facts: Dict[str, Any] = {"unit": config.unit, "kind": scene.kind, "S": _r(xs_), "object":
                             {"position": _r(xa), "height": _r(h), "SA": _r(-p)}}
    if f is not None:
        facts.update(focal_length=_r(f), F=_r(xs_ - f), C=_r(xs_ - 2 * f), radius=_r(2 * f))
    if img.at_infinity:
        facts["image"] = {"at_infinity": True}
    else:
        facts["image"] = {"position": _r(img.x), "height": _r(img.h), "SA'": _r(img.x - xs_),
                          "real": img.x < xs_ - EPS, "magnification": _r(mag)}
    return MirrorSolution(f, img, rays, x_range, y_range, facts)


def mirror_rays(scene: s.MirrorScene, f: Optional[float], img: Conjugate, x_range) -> List[Ray]:
    xs_, xa, h = scene.at, scene.object.at, scene.object.height
    p = xs_ - xa
    colors = {"parallel": "red", "center": "orange!90!black", "focus": "teal", "vertex": "violet"}
    wanted = list(scene.rays) if f is not None else ["parallel", "vertex"]
    hits = []
    for name in dict.fromkeys(wanted):
        if name == "parallel":
            y = h
        elif name == "vertex":
            y = 0.0
        else:
            target = xs_ - (2 * f if name == "center" else f)
            if abs(target - xa) < EPS:
                continue
            y = h + (xs_ - xa) * (0 - h) / (target - xa)
        hits.append((name, y))
    rays = []
    x_left = x_range[0]
    for name, y in hits:
        ray = Ray(name, colors[name], [(xa, h), (xs_, y)])
        if img.at_infinity:
            d = (-p, -h)
        else:
            d = (img.x - xs_, img.h - y)
            if img.x > xs_ + EPS:                   # virtual image behind the mirror
                end = (img.x, img.h)
                if name == "parallel" and f is not None and xs_ - f > img.x:
                    end = (xs_ - f, y + (img.h - y) * (-f) / (img.x - xs_))      # passes F
                ray.virtual.append(((xs_, y), end))
                d = (-d[0], -d[1])
        if abs(d[0]) < EPS:
            continue
        reach = x_left
        if not img.at_infinity and img.x < xs_ and img.x < reach:
            reach = img.x - 0.05 * (x_range[1] - x_range[0])
        t = (reach - xs_) / d[0]
        sizes = [abs(h), abs(y)] + ([abs(img.h)] if not img.at_infinity else [])
        cap = 1.5 * max(sizes)
        if abs(d[1]) > EPS:
            t_cap = ((cap if d[1] > 0 else -cap) - y) / d[1]
            if 0 < t_cap < t:
                t = t_cap
        ray.points.append((xs_ + t * d[0], y + t * d[1]))
        rays.append(ray)
    return rays


# ======================================================================= refraction
def refraction_facts(scene: s.RefractionScene) -> Dict[str, Any]:
    n1, n2, i1 = scene.first.index, scene.second.index, scene.incidence
    out: Dict[str, Any] = {"n1": n1, "n2": n2, "incidence_deg": i1, "reflection_deg": i1}
    sin2 = n1 * math.sin(rad(i1)) / n2
    if n1 > n2:
        out["critical_angle_deg"] = _r(deg(math.asin(n2 / n1)))
    if sin2 > 1 + 1e-12:
        out["total_internal_reflection"] = True
    else:
        i2 = deg(math.asin(min(1.0, sin2)))
        out.update(total_internal_reflection=False, refraction_deg=_r(i2), deviation_deg=_r(abs(i1 - i2)))
    return out


# ======================================================================= prism
def rotate(d: Point, angle_deg: float) -> Point:
    a = rad(angle_deg)
    c, s_ = math.cos(a), math.sin(a)
    return (c * d[0] - s_ * d[1], s_ * d[0] + c * d[1])


def dot(a: Point, b: Point) -> float:
    return a[0] * b[0] + a[1] * b[1]


def unit(d: Point) -> Point:
    n = math.hypot(*d)
    return (d[0] / n, d[1] / n)


def angle_of(d: Point) -> float:
    return deg(math.atan2(d[1], d[0]))


def refract(d: Point, normal: Point, n1: float, n2: float) -> Tuple[Optional[Point], Point]:
    """Refracted and reflected directions of a unit ray d meeting a surface.

    ``normal`` is the unit normal pointing to the side the light goes to. The
    refracted direction is None for total internal reflection."""
    cos_i = dot(d, normal)
    reflected = (d[0] - 2 * cos_i * normal[0], d[1] - 2 * cos_i * normal[1])
    k = n1 / n2
    sin2_t = k * k * (1 - cos_i * cos_i)
    if sin2_t > 1 + 1e-12:
        return None, reflected
    cos_t = math.sqrt(max(0.0, 1 - sin2_t))
    t = (k * d[0] + (cos_t - k * cos_i) * normal[0], k * d[1] + (cos_t - k * cos_i) * normal[1])
    return unit(t), reflected


def _hit_segment(p: Point, d: Point, a: Point, b: Point) -> Optional[Tuple[float, float]]:
    """Distance t along p + t d to the segment [a, b], and the fraction along the segment."""
    e = (b[0] - a[0], b[1] - a[1])
    den = d[0] * (-e[1]) - d[1] * (-e[0])
    if abs(den) < EPS:
        return None
    w = (a[0] - p[0], a[1] - p[1])
    t = (w[0] * (-e[1]) - w[1] * (-e[0])) / den
    u = (d[0] * w[1] - d[1] * w[0]) / den
    if t > 1e-7 and -1e-9 <= u <= 1 + 1e-9:
        return t, u
    return None


@dataclass
class PrismPath:
    index: float
    color: str
    label: Optional[str]
    points: List[Point]           # incoming start, entry, ..., exit
    d_in: Point
    d_out: Optional[Point]
    entry_normal: Point
    exit_normal: Optional[Point]
    reflections: int
    facts: Dict[str, Any]


@dataclass
class PrismSolution:
    apex: Point
    left_base: Point
    right_base: Point
    paths: List[PrismPath]
    facts: Dict[str, Any]


def solve_prism(scene: s.PrismScene) -> PrismSolution:
    a = scene.apex_angle
    half = rad(a / 2)
    L = scene.side
    apex = (0.0, L * math.cos(half))
    lb = (apex[0] - L * math.sin(half), apex[1] - L * math.cos(half))
    rb = (apex[0] + L * math.sin(half), apex[1] - L * math.cos(half))
    faces = {
        "first": (apex, lb, (-math.cos(half), math.sin(half))),     # outward normals
        "second": (apex, rb, (math.cos(half), math.sin(half))),
        "base": (lb, rb, (0.0, -1.0)),
    }
    t = scene.entry
    entry = (apex[0] + t * (lb[0] - apex[0]), apex[1] + t * (lb[1] - apex[1]))
    inward = (math.cos(half), -math.sin(half))
    d_in = rotate(inward, scene.incidence)
    rays = scene.rays or [s.PrismRay(index=scene.index, color="red")]
    paths = []
    for spec_ray in rays:
        n = spec_ray.index
        d, _ = refract(d_in, inward, 1.0, n)
        points = [(entry[0] - 0.6 * L * d_in[0], entry[1] - 0.6 * L * d_in[1]), entry]
        pos, face_now, reflections = entry, "first", 0
        d_out, exit_normal, exit_face = None, None, None
        for _ in range(6):
            best = None
            for name, (fa, fb, _n) in faces.items():
                if name == face_now:
                    continue
                hit = _hit_segment(pos, d, fa, fb)
                if hit and (best is None or hit[0] < best[1]):
                    best = (name, hit[0])
            if best is None:
                break
            name, dist = best
            pos = (pos[0] + dist * d[0], pos[1] + dist * d[1])
            points.append(pos)
            out_normal = faces[name][2]
            refracted, reflected = refract(d, out_normal, n, 1.0)
            if refracted is not None:
                d_out, exit_normal, exit_face = refracted, out_normal, name
                points.append((pos[0] + 0.7 * L * refracted[0], pos[1] + 0.7 * L * refracted[1]))
                break
            d, face_now, reflections = unit(reflected), name, reflections + 1
        r = deg(math.asin(math.sin(rad(scene.incidence)) / n))
        facts: Dict[str, Any] = {"index": n, "refraction_first_face_deg": _r(r)}
        if exit_face == "second" and reflections == 0:
            r2 = a - r
            i2 = deg(math.asin(max(-1.0, min(1.0, n * math.sin(rad(r2))))))
            facts.update(incidence_second_face_deg=_r(r2), emergence_deg=_r(i2),
                         deviation_deg=_r(scene.incidence + i2 - a))
        else:
            facts.update(total_internal_reflections=reflections, exit_face=exit_face)
            if d_out is not None:
                facts["deviation_deg"] = _r(abs(_signed_angle(d_in, d_out)))
        crit = deg(math.asin(1 / n)) if n > 1 else 90.0
        facts["critical_angle_deg"] = _r(crit)
        if n * math.sin(half) < 1:
            im = deg(math.asin(n * math.sin(half)))
            facts.update(minimum_deviation_deg=_r(2 * im - a), incidence_for_minimum_deviation_deg=_r(im))
        paths.append(PrismPath(n, spec_ray.color, spec_ray.label, points, d_in, d_out, (-inward[0], -inward[1]),
                               exit_normal, reflections, facts))
    out = {"apex_angle_deg": a, "incidence_deg": scene.incidence}
    if len(paths) == 1:
        out.update(paths[0].facts)
    else:
        out["rays"] = [p.facts for p in paths]
        devs = [p.facts.get("deviation_deg") for p in paths]
        if all(x is not None for x in devs):
            out["angular_dispersion_deg"] = _r(max(devs) - min(devs))
    return PrismSolution(apex, lb, rb, paths, out)


def _signed_angle(a: Point, b: Point) -> float:
    return deg(math.atan2(a[0] * b[1] - a[1] * b[0], dot(a, b)))
