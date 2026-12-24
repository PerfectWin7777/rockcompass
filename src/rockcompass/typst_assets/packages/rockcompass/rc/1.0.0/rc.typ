// rc.typ: the RockCompass drawing layer for Typst.
// MIT License, Copyright (c) 2026 Tony Winter (PerfectWin).
//
// Built only on Typst's own elements (curve, box, place, tiling, measure):
// RockCompass computes every coordinate in Python; this file measures the
// text, places the nodes and the paths, and clips.
//
// Coordinates are numbers in Typst points, y pointing up, as in TikZ.
// A canvas takes a list of items:
//   - content: paths already drawn in a frame whose origin is the picture
//     origin, y pointing down (the writer flips y);
//   - a node: (k: "n", at: (x, y), lines: (content, ...), ...), see rc-node;
//   - a clip: (k: "clip", shape: fill => curve(...), rect: (x0, y0, x1, y1),
//     items: (...)): the items, drawn inside the shape only.

#let _big = 1000pt

// Width, height above the baseline and depth below it of inline content.
#let rc-metrics(c) = {
  let m = measure(box(c))
  let tall = measure(box[#c#box(width: 0pt, height: _big)]).height
  let d = calc.max(tall - _big, 0pt)
  (w: m.width, h: m.height - d, d: d)
}

// A zero-width box as tall and deep as the text edges in force: TeX's strut.
#let rc-strut() = box(width: 0pt, hide[x])

// The current text colour, for a \rule.
#let rc-current-color() = black

// Lines stacked as TeX does: baselines `skip` apart unless the lines would
// touch, then 1pt (TeX) between them. The box's baseline is the last line's.
#let rc-lines(lines, skip: 12pt, align: "left", width: none, lineskip: 1.00375pt, gaps: ()) = {
  let ms = lines.map(rc-metrics)
  let w = if width != none { width } else { calc.max(0pt, ..ms.map(m => m.w)) }
  let ys = (0pt,)
  for i in range(1, ms.len()) {
    let need = ms.at(i - 1).d + ms.at(i).h
    let gap = if need <= skip { skip } else { need + lineskip }
    // \\[len]: extra space below the line
    ys.push(ys.at(i - 1) + gap + gaps.at(i - 1, default: 0pt))
  }
  let t0 = ms.at(0).h
  let last = ys.at(ys.len() - 1)
  let h = t0 + last
  let d = ms.at(ms.len() - 1).d
  let body = box(width: w, height: h + d, {
    for (i, l) in lines.enumerate() {
      let m = ms.at(i)
      let dx = if align == "center" { (w - m.w) / 2 } else if align == "right" { w - m.w } else { 0pt }
      place(top + left, dx: dx, dy: t0 + ys.at(i) - m.h, box(l))
    }
  })
  (body: body, w: w, h: h, d: d)
}

// LaTeX's \scalebox: the text scaled from its baseline, its box scaled too.
#let rc-scalebox(sx, sy, body) = context {
  let m = rc-metrics(body)
  box(width: m.w * calc.abs(sx), height: (m.h + m.d) * calc.abs(sy), baseline: m.d * calc.abs(sy),
    scale(x: sx * 100%, y: sy * 100%, origin: top + left, box(width: m.w, height: m.h + m.d, body)))
}

// LaTeX's \shortstack: lines 3pt apart (TeX's \lineskip), on the last line's baseline.
#let rc-shortstack(lines, align: "center") = context {
  let r = rc-lines(lines, skip: -1pt, align: align, lineskip: 2.9888pt)
  box(baseline: r.d, r.body)
}

// ------------------------------------------------------------------- mhchem
// mhchem's formulas and arrows (RockCompass's own drawing of what mhchem sets):
// an arrow is an extensible arrow (a bar and a Computer Modern arrow head or
// harpoon) with its labels set as TeX sets the limits of a big operator.
#let _ce-glyph(c, size) = text(font: "New Computer Modern Math", size: size, c)
#let _ce-heads = (
  "->": (none, "→"), "<-": ("←", none), "<->": ("←", "→"), "rh": (none, "⇀"), "lh": ("↽", none))

// One extensible arrow: k1, k2 (mu) around the label above, k4, k5 around the one below.
#let _ce-ext(k1, k2, up, k4, k5, down, minlen, fill, mu) = {
  let wu = if up == none { 0pt } else { k1 * mu + up.m.w + k2 * mu }
  let wd = if down == none { 0pt } else { k4 * mu + down.m.w + k5 * mu }
  (w: calc.max(minlen, wu, wd), up: up, down: down, k1: k1, k4: k4, fill: fill, wu: wu, wd: wd)
}

#let _ce-draw(e, r, dx, size, ex) = {
  let k = size / 10pt
  let a = 0.25 * size
  let hn = if e.fill in ("rh", "lh") { 0.360901 * size } else { 0.366875 * size }
  let yb = r
  let top = yb + hn
  let w = e.w
  let items = ()
  let (left, right) = _ce-heads.at(e.fill)
  let side = 0.083334 * size
  let x0 = side
  let x1 = w - side
  if left != none {
    let g = rc-metrics(_ce-glyph(left, size))
    items.push((x: dx, y: yb + g.h, body: _ce-glyph(left, size)))
    x0 = g.w / 2
  }
  if right != none {
    let g = rc-metrics(_ce-glyph(right, size))
    items.push((x: dx + w - g.w, y: yb + g.h, body: _ce-glyph(right, size)))
    x1 = w - g.w / 2
  }
  let t = 0.4pt * k
  items.push((x: dx + x0, y: yb + a + t / 2, body: rect(width: x1 - x0, height: t, fill: text.fill, stroke: none)))
  let hi = top
  let lo = yb
  if e.up != none {
    let m = e.up.m
    let y = top + calc.max(1.11111pt, 2pt - m.d) + m.d
    if e.up.body != none {
      items.push((x: dx + (w - e.wu) / 2 + e.k1 * e.mu, y: y + m.h, body: box(e.up.body)))
    }
    hi = y + m.h + 1pt
  }
  if e.down != none {
    let m = e.down.m
    let y = yb - 6pt + 1.25 * ex - m.h
    if e.down.body != none {
      items.push((x: dx + (w - e.wd) / 2 + e.k4 * e.mu, y: y + m.h, body: box(e.down.body)))
    }
    lo = yb - 6pt - calc.max(0pt, m.d - (1.25 * ex - m.h)) - 1pt
  }
  (items: items, hi: hi, lo: lo)
}

#let rc-ce-arrow(name, above, below, size: 10pt, em: 10pt, ex: 4.30555pt, mu: 0.45525pt, thick: 2.77778pt) = context {
  let label(body) = if body == none { none } else {
    let tight = text(top-edge: "bounds", bottom-edge: "bounds", body)
    (m: rc-metrics(tight), body: tight)
  }
  let A = label(above)
  let B = label(below)
  let ph(l, extra) = if l == none { none } else { (m: (w: l.m.w + extra, h: 0pt, d: 0pt), body: none) }
  let minlen = 2 * em
  let ext(k1, k2, up, k4, k5, down, len, fill) = {
    let e = _ce-ext(k1, k2, up, k4, k5, down, len, fill, mu)
    e.insert("mu", mu)
    e
  }
  let r = 0.22 * ex
  // (ext, raise, shift, takes width)
  let parts = if name == "yields" {
    ((ext(5, 9, A, 5, 9, B, minlen, "->"), 0pt, 0pt, true),)
  } else if name == "yieldsLeft" {
    ((ext(9, 5, A, 9, 5, B, minlen, "<-"), 0pt, 0pt, true),)
  } else if name == "mesomerism" {
    ((ext(9, 9, A, 9, 9, B, minlen, "<->"), 0pt, 0pt, true),)
  } else if name == "yieldsLeftRight" {
    ((ext(9, 9, A, 9, 9, ph(B, 0pt), minlen, "->"), 0.44 * ex, 0pt, false),
     (ext(9, 9, ph(A, 0pt), 9, 9, B, minlen, "<-"), -0.44 * ex, 0pt, true))
  } else if name == "equilibrium" {
    let up = if B == none { ext(5, 9, A, 9, 9, none, minlen, "rh") } else { ext(9, 9, A, 9, 5, ph(B, 0pt), minlen, "rh") }
    let low = if A == none { ext(9, 9, none, 9, 5, B, minlen, "lh") } else { ext(5, 9, ph(A, 0pt), 9, 9, B, minlen, "lh") }
    ((up, r, 0pt, false), (low, -r, 0pt, true))
  } else if name == "equilibriumRight" {
    if A == none {
      let up = if B == none { ext(0, 0, none, 0, 0, none, minlen, "rh") } else { ext(0, 0, none, 9, 5, ph(B, em), minlen, "rh") }
      ((ext(0, 0, none, 9, 5, B, minlen - em, "lh"), -r, 0.5 * em, false), (up, r, 0pt, true))
    } else {
      let up = if B == none { ext(5, 9, A, 0, 0, none, minlen, "rh") } else { ext(9, 9, A, 9, 9, ph(B, em), minlen, "rh") }
      ((ext(5, 9, ph(A, -em), 9, 9, B, minlen - em, "lh"), -r, 0.5 * em, false), (up, r, 0pt, true))
    }
  } else if name == "equilibriumLeft" {
    if B == none {
      let low = if A == none { ext(0, 0, none, 0, 0, none, minlen, "lh") } else { ext(5, 9, ph(A, em), 0, 0, none, minlen, "lh") }
      ((ext(5, 9, A, 0, 0, none, minlen - em, "rh"), r, 0.5 * em, false), (low, -r, 0pt, true))
    } else {
      let low = if A == none { ext(0, 0, none, 9, 5, B, minlen, "lh") } else { ext(9, 9, ph(A, em), 9, 9, B, minlen, "lh") }
      ((ext(9, 9, A, 5, 9, ph(B, -em), minlen - em, "rh"), r, 0.5 * em, false), (low, -r, 0pt, true))
    }
  } else {
    ((ext(5, 9, A, 5, 9, B, minlen, "->"), 0pt, 0pt, true),)
  }
  let width = 0pt
  let hi = 0pt
  let lo = 0pt
  let items = ()
  for (e, raise, shift, takes) in parts {
    let d = _ce-draw(e, raise, shift, size, ex)
    items += d.items
    hi = calc.max(hi, d.hi)
    lo = calc.min(lo, d.lo)
    if takes { width = e.w }
  }
  h(thick)
  box(width: width, height: hi - lo, baseline: -lo, {
    for it in items { place(top + left, dx: it.x, dy: hi - it.y, it.body) }
  })
  h(thick)
}

// A text-style fraction (TeX's num2, denom2 and \nulldelimiterspace).
#let rc-ce-frac(num, den, size: 10pt) = context {
  let k = size / 10pt
  let a = 0.25 * size
  let mn = rc-metrics(num)
  let md = rc-metrics(den)
  let w = calc.max(mn.w, md.w)
  let yn = 3.93732pt * k
  let yd = -3.44841pt * k
  let hi = yn + mn.h
  let lo = yd - md.d
  box(width: w + 2.4pt, height: hi - lo, baseline: -lo, {
    place(top + left, dx: 1.2pt + (w - mn.w) / 2, dy: hi - yn - mn.h, box(num))
    place(top + left, dx: 1.2pt + (w - md.w) / 2, dy: hi - yd - md.h, box(den))
    place(top + left, dx: 1.2pt, dy: hi - a - 0.2pt * k, rect(width: w, height: 0.4pt * k, fill: text.fill, stroke: none))
  })
}

// ------------------------------------------------------------------- tables
// A LaTeX tabular. cols: ((align: "l"|"c"|"r", width: length | none,
// lpad: length, rpad: length), ...); rules: a vertical rule at each of the
// n + 1 boundaries; rows: ((cells: ((body, span, align, lpad, rpad), ...)) |
// (rule: thickness, above: length, below: length)); strut: (h, d).
// Vertical rules at a column boundary: a count (or true/false), drawn
// \doublerulesep (2pt) apart.
#let _rule-n(r) = if type(r) == bool { if r { 1 } else { 0 } } else { r }
#let _rule-w(r, rule) = { let n = _rule-n(r); if n == 0 { 0pt } else { n * rule + (n - 1) * 2pt } }

#let rc-tabular(cols, rules, rows, strut: (8.4pt, 3.6pt), valign: "c", axis: 2.5pt, rule: 0.4pt, skip: 12pt, paint: black) = context {
  let n = cols.len()
  let widths = cols.map(c => if c.width != none { c.width } else { 0pt })
  let laid = ()
  for r in rows {
    if "cells" in r {
      let cells = ()
      let col = 0
      for (body, span, al, lp, rp, ..own) in r.cells {
        let c = if col < n and cols.at(col).width != none and span == 1 {
          // A p{} cell: a justified paragraph whose first baseline sits on the
          // row's baseline, lines `skip` apart, as LaTeX sets a \parbox[t].
          let w = cols.at(col).width
          let m = rc-metrics(body)
          let par-body = block(width: w, {
            set text(top-edge: "baseline", bottom-edge: "baseline")
            set par(leading: skip, justify: true)
            body
          })
          let extra = measure(par-body).height
          (body: box(width: w, height: m.h + extra + m.d, place(top + left, dy: m.h, par-body)),
           w: w, h: m.h, d: extra + m.d)
        } else { rc-lines((body,)) }
        cells.push((col: col, span: span, align: al, lp: lp, rp: rp, m: c, fill: own.at(0, default: none)))
        if span == 1 and col < n { widths.at(col) = calc.max(widths.at(col), c.w) }
        col += span
      }
      laid.push((cells: cells, fill: r.at("fill", default: none)))
    } else { laid.push(r) }
  }
  // (a closure would capture `widths` as it is now: pass it explicitly)
  let box-w(w, i) = cols.at(i).lpad + w.at(i) + cols.at(i).rpad
  // A wide \multicolumn cell widens the last column it covers.
  for r in laid {
    if "cells" in r {
      for c in r.cells {
        if c.span > 1 or c.lp != cols.at(c.col).lpad or c.rp != cols.at(calc.min(c.col + c.span, n) - 1).rpad {
          let last = calc.min(c.col + c.span, n) - 1
          let room = range(c.col, last + 1).map(i => box-w(widths, i)).sum() + range(c.col + 1, last + 1).map(i => _rule-w(rules.at(i), rule)).sum(default: 0pt)
          let need = c.lp + c.m.w + c.rp
          if need > room { widths.at(last) += need - room }
        }
      }
    }
  }
  // A vertical rule takes its width, as LaTeX's | does (|| is two rules
  // \doublerulesep apart): column i runs from xs.at(i) to ends.at(i), the
  // rules at boundary i are drawn just before column i.
  let rw(i) = _rule-w(rules.at(i), rule)
  let xs = ()
  let ends = ()
  let x = 0pt
  for i in range(n) {
    x += rw(i)
    xs.push(x)
    x += box-w(widths, i)
    ends.push(x)
  }
  let W = x + rw(n)
  let heights = ()
  for r in laid {
    if "cells" in r {
      let h = calc.max(strut.at(0), ..r.cells.map(c => c.m.h))
      let d = calc.max(strut.at(1), ..r.cells.map(c => c.m.d))
      heights.push(h + d)
    } else { heights.push(r.above + r.rule + r.below) }
  }
  let H = heights.sum(default: 0pt)
  let body = box(width: W, height: H, {
    let y = 0pt
    for (i, r) in laid.enumerate() {
      if "cells" in r {
        let h = calc.max(strut.at(0), ..r.cells.map(c => c.m.h))
        // colortbl's \rowcolor: the whole row, rules drawn over it
        if r.fill != none { place(top + left, dy: y, rect(width: W, height: heights.at(i), fill: r.fill, stroke: none)) }
        for c in r.cells {
          let last = calc.min(c.col + c.span, n) - 1
          // colortbl's \cellcolor
          if c.fill != none {
            place(top + left, dx: xs.at(c.col), dy: y, rect(width: ends.at(last) - xs.at(c.col), height: heights.at(i), fill: c.fill, stroke: none))
          }
          let x0 = xs.at(c.col) + c.lp
          let x1 = ends.at(last) - c.rp
          let free = x1 - x0 - c.m.w
          let dx = if c.align == "c" { free / 2 } else if c.align == "r" { free } else { 0pt }
          place(top + left, dx: x0 + dx, dy: y + h - c.m.h, c.m.body)
        }
      } else {
        place(top + left, dy: y + r.above + r.rule / 2, line(start: (0pt, 0pt), end: (W, 0pt), stroke: r.rule + paint))
      }
      y += heights.at(i)
    }
    for (i, on) in rules.enumerate() {
      let start = if i == 0 { 0pt } else { ends.at(i - 1) }
      for k in range(_rule-n(on)) {
        let rx = start + rule / 2 + k * (rule + 2pt)
        place(top + left, line(start: (rx, 0pt), end: (rx, H), stroke: rule + paint))
      }
    }
  })
  let first = if laid.len() > 0 and "cells" in laid.at(0) { heights.at(0) - strut.at(1) } else { 0pt }
  let base = if valign == "t" { first } else if valign == "b" { H } else { H / 2 + axis }
  box(baseline: H - base, body)
}

// -------------------------------------------------------------------- nodes
// The outline of a node shape around its centre, as curve segments (y down).
#let _shape-curve(n, w, h, stroke, fill) = {
  let s = n.at("shape", default: "rectangle")
  if s == "circle" {
    let r = calc.max(w, h) / 2
    return place(top + left, dx: w / 2 - r, dy: h / 2 - r, circle(radius: r, stroke: stroke, fill: fill))
  }
  if s == "ellipse" {
    return place(top + left, ellipse(width: w, height: h, stroke: stroke, fill: fill))
  }
  if s == "star" or s == "regular polygon" or s == "diamond" {
    let pts = ()
    let (cx, cy) = (w / 2, h / 2)
    if s == "diamond" {
      pts = ((cx, 0pt), (w, cy), (cx, h), (0pt, cy))
    } else {
      let k = n.at("points", default: 5)
      let ro = w / 2
      let rot = n.at("border-rotate", default: 0)
      if s == "star" {
        let ri = ro / n.at("ratio", default: 1.5)
        for i in range(2 * k) {
          let a = (90 + rot + i * 180 / k) * 1deg
          let r = if calc.rem(i, 2) == 0 { ro } else { ri }
          pts.push((cx + r * calc.cos(a), cy - r * calc.sin(a)))
        }
      } else {
        for i in range(k) {
          let a = (90 + rot + 180 / k + i * 360 / k) * 1deg
          pts.push((cx + ro * calc.cos(a), cy - ro * calc.sin(a)))
        }
      }
    }
    let segs = (curve.move(pts.at(0)),) + pts.slice(1).map(p => curve.line(p)) + (curve.close(),)
    return place(top + left, curve(stroke: stroke, fill: fill, ..segs))
  }
  let radius = n.at("rounded", default: 0pt)
  place(top + left, rect(width: w, height: h, stroke: stroke, fill: fill, radius: radius))
}

// Size of the shape and position of the text inside it.
#let _node-layout(n) = {
  let t = if n.at("par", default: none) != none {
    let b = box(n.par)
    let m = rc-metrics(b)
    let edges = n.at("par-edges", default: none)
    if edges == none {
      (body: b, w: m.w, h: m.h, d: m.d)
    } else {
      // The paragraph's lines carry strut edges; TeX's first line starts at
      // its natural height and the last ends at its natural depth.
      let first-h = rc-metrics(n.par-first).h
      let last-d = rc-metrics(n.par-last).d
      let full = m.h + m.d
      let d = full - edges.at(0) - edges.at(1) + last-d
      (body: box(width: m.w, height: first-h + d, place(top + left, dy: first-h - edges.at(0), b)),
       w: m.w, h: first-h, d: d)
    }
  } else if n.lines.len() == 1 and n.at("width", default: none) == none {
    let m = rc-metrics(n.lines.at(0))
    (body: box(n.lines.at(0)), w: m.w, h: m.h, d: m.d)
  } else {
    rc-lines(n.lines, skip: n.at("skip", default: 12pt), align: n.at("align", default: "left"),
      width: n.at("width", default: none), gaps: n.at("gaps", default: ()))
  }
  // TikZ's text height and text depth replace the text's own (it may overflow).
  let th-set = n.at("theight", default: none)
  let td-set = n.at("tdepth", default: none)
  if th-set != none or td-set != none {
    let h2 = if th-set != none { th-set } else { t.h }
    let d2 = if td-set != none { td-set } else { t.d }
    t = (body: box(width: t.w, height: h2 + d2, place(top + left, dy: h2 - t.h, t.body)), w: t.w, h: h2, d: d2)
  }
  let xs = n.at("xsep", default: 3.32pt)
  let ys = n.at("ysep", default: 3.32pt)
  let s = n.at("shape", default: "rectangle")
  let (tw, th) = (t.w, t.h + t.d)
  let (w, h) = (tw + 2 * xs, th + 2 * ys)
  if s == "circle" {
    let dia = calc.max(calc.sqrt(calc.pow(w.pt(), 2) + calc.pow(h.pt(), 2)) * 1pt, n.at("minw", default: 0pt), n.at("minh", default: 0pt))
    (w, h) = (dia, dia)
  } else if s == "ellipse" {
    (w, h) = (calc.max(w * calc.sqrt(2), n.at("minw", default: 0pt)), calc.max(h * calc.sqrt(2), n.at("minh", default: 0pt)))
  } else if s == "star" or s == "regular polygon" or s == "diamond" {
    let dia = calc.max(calc.sqrt(calc.pow(w.pt(), 2) + calc.pow(h.pt(), 2)) * 1pt * (if s == "star" { 1.5 } else { 1 }),
      n.at("minw", default: 0pt), n.at("minh", default: 0pt))
    (w, h) = if s == "diamond" { (w * 2, h * 2) } else { (dia, dia) }
    (w, h) = (calc.max(w, n.at("minw", default: 0pt)), calc.max(h, n.at("minh", default: 0pt)))
  } else {
    (w, h) = (calc.max(w, n.at("minw", default: 0pt)), calc.max(h, n.at("minh", default: 0pt)))
  }
  // Baseline of the text, from the centre of the shape (y up).
  let base = -(t.h - t.d) / 2
  (t: t, w: w, h: h, base: base)
}

// Offset from the shape centre to an anchor (y up), outer sep included.
#let _anchor(n, lay) = {
  let a = n.at("anchor", default: "center")
  let o = n.at("outer", default: 0.2pt)
  let (hw, hh) = (lay.w / 2 + o, lay.h / 2 + o)
  let s = n.at("shape", default: "rectangle")
  let round = s == "circle" or s == "star" or s == "regular polygon"
  if type(a) == int or type(a) == float {
    let r = a * 1deg
    let (c, si) = (calc.cos(r), calc.sin(r))
    if round { return (c * hw, si * hh) }
    if s == "ellipse" { return (c * hw, si * hh) }
    let t = calc.min(
      if calc.abs(c) > 1e-9 { hw / calc.abs(c) } else { 1e9pt },
      if calc.abs(si) > 1e-9 { hh / calc.abs(si) } else { 1e9pt })
    return (c * t, si * t)
  }
  if a == "center" or a == "mid" or a == "text" { return (0pt, if a == "mid" { lay.base + 2.15pt } else { 0pt }) }
  if a.starts-with("base") or a.starts-with("mid") {
    let y = if a.starts-with("mid") { lay.base + 2.15pt } else { lay.base }
    let x = if a.ends-with("west") { -hw } else if a.ends-with("east") { hw } else { 0pt }
    return (x, y)
  }
  let diag = a.contains(" ")
  let k = if round and diag { calc.sqrt(0.5) } else { 1 }
  let x = if a.contains("east") { hw * k } else if a.contains("west") { -hw * k } else { 0pt }
  let y = if a.contains("north") { hh * k } else if a.contains("south") { -hh * k } else { 0pt }
  (x, y)
}

// A point of a placed node: its anchor `a`, in canvas points.
#let _point-on(p, a) = {
  if p.at("node", default: none) == none {
    // A box around several nodes (a scope's local bounding box): no outer sep.
    let (cx, cy) = ((p.x0 + p.x1) / 2, (p.y0 + p.y1) / 2)
    let (hw, hh) = ((p.x1 - p.x0) / 2, (p.y1 - p.y0) / 2)
    if type(a) == int or type(a) == float {
      let r = a * 1deg
      let (c, si) = (calc.cos(r), calc.sin(r))
      let t = calc.min(
        if calc.abs(c) > 1e-9 { hw / calc.abs(c) } else { 1e9pt },
        if calc.abs(si) > 1e-9 { hh / calc.abs(si) } else { 1e9pt })
      return (cx + c * t, cy + si * t)
    }
    let x = if a.contains("east") { p.x1 } else if a.contains("west") { p.x0 } else { cx }
    let y = if a.contains("north") { p.y1 } else if a.contains("south") { p.y0 } else { cy }
    return (x, y)
  }
  let (ax, ay) = _anchor(p.node + (anchor: a), p.lay).map(v => v * p.node.at("scale", default: 1))
  let r = p.rot * 1deg
  let (c, s) = (calc.cos(r), calc.sin(r))
  (p.cx + ax * c - ay * s, p.cy + ax * s + ay * c)
}

// Place one node: returns its extent (x0, y0, x1, y1), where to put its
// content (left, top) and the content, in points, y up. `names` holds the
// nodes placed before it, by name, for a node placed on another one.
#let rc-node(n, names: (:)) = {
  let lay = _node-layout(n)
  // A node under transform shape (or with a scale of its own) is drawn scaled by k.
  let k = n.at("scale", default: 1)
  let (ax, ay) = _anchor(n, lay).map(v => v * k)
  let rot = n.at("rot", default: 0)
  let r = rot * 1deg
  let (c, s) = (calc.cos(r), calc.sin(r))
  // The anchor turns with the node; the node turns about its anchor.
  let (rx, ry) = (ax * c - ay * s, ax * s + ay * c)
  let (x, y) = if type(n.at) == dictionary and "between" in n.at {
    // On the line through two node points: a fraction t along it, or at abscissa x.
    let (pa, pb) = n.at.between.map(q => {
      let t = names.at(q.ref, default: none)
      assert(t != none, message: "rc: no node named " + q.ref)
      let (px, py) = _point-on(t, q.anchor)
      (px + q.dx * 1pt, py + q.dy * 1pt)
    })
    let (ux, uy) = (pb.at(0) - pa.at(0), pb.at(1) - pa.at(1))
    let t = if "t" in n.at { n.at.t } else if calc.abs(ux.pt()) < 1e-9 { 0 } else {
      (n.at.x * 1pt - pa.at(0)) / ux
    }
    (pa.at(0) + ux * t + n.at.dx * 1pt, pa.at(1) + uy * t + n.at.dy * 1pt)
  } else if type(n.at) == dictionary {
    let target = names.at(n.at.ref, default: none)
    assert(target != none, message: "rc: no node named " + n.at.ref)
    let (px, py) = _point-on(target, n.at.anchor)
    let (qx, qy) = (px + n.at.dx * 1pt, py + n.at.dy * 1pt)
    if n.at.at("x", default: none) != none { qx = n.at.x * 1pt }
    if n.at.at("y", default: none) != none { qy = n.at.y * 1pt }
    let yref = n.at.at("yref", default: none)
    if yref != none {
      let other = names.at(yref.ref, default: none)
      assert(other != none, message: "rc: no node named " + yref.ref)
      qy = _point-on(other, yref.anchor).at(1) + yref.dy * 1pt
    }
    (qx, qy)
  } else { (n.at.at(0) * 1pt, n.at.at(1) * 1pt) }
  let (cx, cy) = (x - rx, y - ry)
  let shape = box(width: lay.w, height: lay.h, {
    let stroke = n.at("stroke", default: none)
    let fill = n.at("fill", default: none)
    if stroke != none or fill != none { _shape-curve(n, lay.w, lay.h, stroke, fill) }
    let t = lay.t
    place(top + left, dx: (lay.w - t.w) / 2, dy: lay.h / 2 - lay.base - t.h, t.body)
  })
  // The bounding box of the outer border (outer sep included).
  let o = n.at("outer", default: 0.2pt)
  let (bw, bh) = ((lay.w + 2 * o) * k, (lay.h + 2 * o) * k)
  let (ew, eh) = (calc.abs(c) * bw + calc.abs(s) * bh, calc.abs(s) * bw + calc.abs(c) * bh)
  let shape = if k != 1 { scale(k * 100%, reflow: true, shape) } else { shape }
  let body = if rot != 0 { rotate(-rot * 1deg, reflow: true, shape) } else { shape }
  let m = measure(body)
  (x0: cx - ew / 2, y0: cy - eh / 2, x1: cx + ew / 2, y1: cy + eh / 2,
   left: cx - m.width / 2, top: cy + m.height / 2, body: body,
   node: n, lay: lay, cx: cx, cy: cy, rot: rot)
}

// -------------------------------------------------------------------- links
// The centre of a placed node, or of a box around several nodes.
#let _centre-of(p) = if p.at("node", default: none) == none {
  ((p.x0 + p.x1) / 2, (p.y0 + p.y1) / 2)
} else { (p.cx, p.cy) }

// A line through points and nodes (the writer's Link): its points in canvas
// points, y up, once the nodes it names are placed. A point on a node with no
// anchor is on the node's border, toward its neighbour (TikZ's (a) -- (b)).
// A curved link (TikZ's to[bend left], to[out=.., in=..]) gives its two ends
// and two control points, and leaves each node at its out or in angle.
#let _len(dx, dy) = calc.sqrt(calc.pow(dx.pt(), 2) + calc.pow(dy.pt(), 2)) * 1pt

#let _link-points(it, names) = {
  let target(q) = {
    let t = names.at(q.ref, default: none)
    assert(t != none, message: "rc: no node named " + q.ref)
    t
  }
  let on-border(q, angle) = {
    let t = target(q)
    let (x, y) = _point-on(t, angle - t.at("rot", default: 0))
    (x + q.dx * 1pt, y + q.dy * 1pt)
  }
  // Where each point aims: the point itself, an anchor, or a node's centre.
  let aims = it.pts.map(q => {
    if type(q) == dictionary {
      let t = target(q)
      let (x, y) = if q.anchor == none { _centre-of(t) } else { _point-on(t, q.anchor) }
      (x + q.dx * 1pt, y + q.dy * 1pt)
    } else { (q.at(0) * 1pt, q.at(1) * 1pt) }
  })
  let border(k, angle) = {
    let q = it.pts.at(k)
    if type(q) == dictionary and q.anchor == none { on-border(q, angle) } else { aims.at(k) }
  }
  let c = it.at("curve", default: none)
  if c != none {
    let (a, b) = (aims.at(0), aims.at(1))
    let dir = calc.atan2((b.at(0) - a.at(0)).pt(), (b.at(1) - a.at(1)).pt()).deg()
    let out = if c.bend != none { dir + c.bend } else if c.out != none { c.out } else { 45 }
    let inn = if c.bend != none { dir + 180 - c.bend } else if c.into != none { c.into } else { 135 }
    let (s, e) = (border(0, out), border(1, inn))
    let d = calc.max(_len(e.at(0) - s.at(0), e.at(1) - s.at(1)) * 0.3915 * c.loose, c.at("min", default: 0) * 1pt)
    let c1 = (s.at(0) + d * calc.cos(out * 1deg), s.at(1) + d * calc.sin(out * 1deg))
    let c2 = (e.at(0) + d * calc.cos(inn * 1deg), e.at(1) + d * calc.sin(inn * 1deg))
    return (pts: (s, c1, c2, e), curved: true)
  }
  let n = aims.len()
  (pts: range(n).map(k => {
    let q = it.pts.at(k)
    if type(q) == dictionary and q.anchor == none {
      let (cx, cy) = _centre-of(target(q))
      let (ox, oy) = aims.at(if k == 0 { 1 } else { k - 1 })
      let (dx, dy) = (ox - cx, oy - cy)
      if calc.abs(dx.pt()) < 1e-9 and calc.abs(dy.pt()) < 1e-9 { (cx, cy) } else {
        border(k, calc.atan2(dx.pt(), dy.pt()).deg())
      }
    } else { aims.at(k) }
  }), curved: false)
}

// The point a fraction t along a link's geometry (a line or one cubic).
#let _link-at(g, t) = {
  let p = g.pts
  if g.curved {
    let u = 1 - t
    let (a, b, c, d) = (u * u * u, 3 * u * u * t, 3 * u * t * t, t * t * t)
    (a * p.at(0).at(0) + b * p.at(1).at(0) + c * p.at(2).at(0) + d * p.at(3).at(0),
     a * p.at(0).at(1) + b * p.at(1).at(1) + c * p.at(2).at(1) + d * p.at(3).at(1))
  } else {
    let (q, r) = (p.at(p.len() - 2), p.at(p.len() - 1))
    (q.at(0) + (r.at(0) - q.at(0)) * t, q.at(1) + (r.at(1) - q.at(1)) * t)
  }
}

// A link's line, tips and text, in canvas points, ready to draw.
#let _link-shape(it, names) = {
  let g = _link-points(it, names)
  let pts = g.pts
  let n = pts.len()
  // The text along it sits on the link as drawn before shortening (as in TikZ).
  let labels = it.at("labels", default: ()).map(l => {
    let (px, py) = _link-at(g, l.pos)
    let at = (px.pt() + l.node.at.at(0) - l.origin.at(0), py.pt() + l.node.at.at(1) - l.origin.at(1))
    rc-node(l.node + (at: at), names: names)
  })
  let tips = ()
  // Each end, the point beside it that gives its direction, and what to cut.
  let ends = ((0, 1, it.shorten.at(0) * 1pt, it.start), (n - 1, n - 2, it.shorten.at(1) * 1pt, it.end))
  for (k, j, short, chain) in ends {
    let (dx, dy) = (pts.at(k).at(0) - pts.at(j).at(0), pts.at(k).at(1) - pts.at(j).at(1))
    let l = _len(dx, dy)
    let (ux, uy) = if l == 0pt { (1, 0) } else { (dx / l, dy / l) }
    let back(pts, d) = {
      // Move the end inward by d; a curve moves its control point with it.
      pts.at(k) = (pts.at(k).at(0) - ux * d, pts.at(k).at(1) - uy * d)
      if g.curved { pts.at(j) = (pts.at(j).at(0) - ux * d, pts.at(j).at(1) - uy * d) }
      pts
    }
    pts = back(pts, short)
    if chain != none {
      let p = pts.at(k)
      let map(u, v) = (p.at(0) + (u * ux - v * uy) * 1pt, p.at(1) + (u * uy + v * ux) * 1pt)
      for shape in chain.shapes {
        tips.push((style: shape.style, segs: shape.segs.map(s => {
          if s.at(0) == "z" { s } else {
            let out = (s.at(0),)
            for m in range(1, s.len(), step: 2) { out.push(map(s.at(m), s.at(m + 1))) }
            out
          }
        })))
      }
      pts = back(pts, chain.cut * 1pt)
    }
  }
  (pts: pts, curved: g.curved, tips: tips, labels: labels)
}

#let _link-draw(it, shape, ox, oy) = {
  let at(q) = (q.at(0) - ox, oy - q.at(1))
  let p = shape.pts
  for s in it.strokes {
    let parts = if shape.curved {
      (curve.move(at(p.at(0))), curve.cubic(at(p.at(1)), at(p.at(2)), at(p.at(3))))
    } else { (curve.move(at(p.at(0))),) + p.slice(1).map(q => curve.line(at(q))) }
    place(top + left, curve(stroke: s, ..parts))
  }
  for t in shape.tips {
    let parts = t.segs.map(s => {
      if s.at(0) == "m" { curve.move(at(s.at(1))) }
      else if s.at(0) == "l" { curve.line(at(s.at(1))) }
      else if s.at(0) == "c" { curve.cubic(at(s.at(1)), at(s.at(2)), at(s.at(3))) }
      else { curve.close(mode: "straight") }
    })
    place(top + left, curve(..t.style, ..parts))
  }
  for l in shape.labels { place(top + left, dx: l.left - ox, dy: oy - l.top, l.body) }
}

// ------------------------------------------------------------------- canvas
#let _lay-items(items, acc) = {
  let (x0, y0, x1, y1) = acc.box
  for it in items {
    if type(it) == dictionary and it.at("k", default: none) == "n" {
      if type(it.at) == dictionary and it.at.at("ref", default: none) == "current bounding box" {
        // TikZ's box around everything drawn so far.
        acc.names.insert("current bounding box", (x0: x0, y0: y0, x1: x1, y1: y1))
      }
      let p = rc-node(it, names: acc.names)
      let (a, b, c, d) = (p.x0, p.y0, p.x1, p.y1)
      let cl = it.at("clamp", default: none)
      if cl != none {
        a = calc.max(a, cl.at(0) * 1pt); b = calc.max(b, cl.at(1) * 1pt)
        c = calc.min(c, cl.at(2) * 1pt); d = calc.min(d, cl.at(3) * 1pt)
      }
      if a <= c and b <= d {
        x0 = calc.min(x0, a); y0 = calc.min(y0, b); x1 = calc.max(x1, c); y1 = calc.max(y1, d)
      }
      acc.nodes.push(p)
      let name = it.at("name", default: none)
      if name != none { acc.names.insert(name, p) }
    } else if type(it) == dictionary and it.at("k", default: none) == "e" {
      let shape = _link-shape(it, acc.names)
      for q in shape.pts {
        x0 = calc.min(x0, q.at(0)); y0 = calc.min(y0, q.at(1))
        x1 = calc.max(x1, q.at(0)); y1 = calc.max(y1, q.at(1))
      }
      for l in shape.labels {
        x0 = calc.min(x0, l.x0); y0 = calc.min(y0, l.y0); x1 = calc.max(x1, l.x1); y1 = calc.max(y1, l.y1)
      }
      acc.links.insert(it.id, shape)
    } else if type(it) == dictionary and it.at("k", default: none) == "clip" {
      acc.box = (x0, y0, x1, y1)
      acc = _lay-items(it.items, acc)
      (x0, y0, x1, y1) = acc.box
    } else if type(it) == dictionary and it.at("k", default: none) == "mx" {
      // TikZ's \matrix: each column as wide as its widest cell, each row as tall as its tallest.
      let ext = it.rows.map(r => r.map(c => if c == none { none } else {
        let p = rc-node(c, names: acc.names)
        (w: p.cx - p.x0, e: p.x1 - p.cx, n: p.y1 - p.cy, s: p.cy - p.y0)
      }))
      let ncol = calc.max(..it.rows.map(r => r.len()))
      let col(j, key) = calc.max(0pt, ..ext.map(r => if j < r.len() and r.at(j) != none { r.at(j).at(key) } else { 0pt }))
      let row(i, key) = calc.max(0pt, ..ext.at(i).map(c => if c == none { 0pt } else { c.at(key) }))
      let xs = ()
      for j in range(ncol) {
        xs.push(if j == 0 { col(0, "w") } else { xs.at(j - 1) + col(j - 1, "e") + it.csep * 1pt + col(j, "w") })
      }
      let ys = ()
      for i in range(it.rows.len()) {
        ys.push(if i == 0 { -row(0, "n") } else { ys.at(i - 1) - row(i - 1, "s") - it.rsep * 1pt - row(i, "n") })
      }
      let right = xs.at(ncol - 1) + col(ncol - 1, "e")
      let bottom = ys.at(it.rows.len() - 1) - row(it.rows.len() - 1, "s")
      let (dx, dy) = (it.at.at(0) * 1pt - right / 2, it.at.at(1) * 1pt - bottom / 2)
      let (px, py) = (it.pad.at(0) * 1pt, it.pad.at(1) * 1pt)
      x0 = calc.min(x0, dx - px); y0 = calc.min(y0, dy + bottom - py)
      x1 = calc.max(x1, dx + right + px); y1 = calc.max(y1, dy + py)
      for (i, r) in it.rows.enumerate() {
        for (j, c) in r.enumerate() {
          if c == none { continue }
          let placed = c
          placed.at = ((xs.at(j) + dx).pt(), (ys.at(i) + dy).pt())
          let p = rc-node(placed, names: acc.names)
          x0 = calc.min(x0, p.x0); y0 = calc.min(y0, p.y0); x1 = calc.max(x1, p.x1); y1 = calc.max(y1, p.y1)
          acc.nodes.push(p)
          let name = c.at("name", default: none)
          if name != none { acc.names.insert(name, p) }
        }
      }
      if it.at("name", default: none) != none {
        acc.names.insert(it.name, (x0: dx - px, y0: dy + bottom - py, x1: dx + right + px, y1: dy + py))
      }
    } else if type(it) == dictionary and it.at("k", default: none) == "group" {
      // A scope with a local bounding box: lay its nodes, then name their box.
      let inner = _lay-items(it.items, (box: (1e6pt, 1e6pt, -1e6pt, -1e6pt), nodes: acc.nodes, names: acc.names, links: acc.links))
      let (a, b, c, d) = inner.box
      acc.nodes = inner.nodes
      acc.names = inner.names
      acc.links = inner.links
      if a <= c and b <= d {
        acc.names.insert(it.name, (x0: a, y0: b, x1: c, y1: d))
        x0 = calc.min(x0, a); y0 = calc.min(y0, b); x1 = calc.max(x1, c); y1 = calc.max(y1, d)
      }
    }
  }
  acc.box = (x0, y0, x1, y1)
  acc
}

#let _draw-items(items, nodes, ox, oy, W, H) = {
  let i = nodes.i
  for it in items {
    if type(it) == dictionary and it.at("k", default: none) == "n" {
      let p = nodes.list.at(i)
      i += 1
      place(top + left, dx: p.left - ox, dy: oy - p.top, p.body)
    } else if type(it) == dictionary and it.at("k", default: none) == "e" {
      _link-draw(it, nodes.links.at(it.id), ox, oy)
    } else if type(it) == dictionary and it.at("k", default: none) == "clip" {
      let start = i
      let count = it.at("nodes", default: 0)
      let inner = _draw-items(it.items, (list: nodes.list, i: start, links: nodes.links), ox, oy, W, H)
      i += count
      if it.at("rect", default: none) != none {
        // A rectangle: a clipping box, the items drawn in canvas space inside it.
        let (a, b, c, d) = it.rect.map(v => v * 1pt)
        place(top + left, dx: a - ox, dy: oy - d, box(width: c - a, height: d - b, clip: true,
          place(top + left, dx: ox - a, dy: d - oy, box(width: W, height: H, inner))))
      } else {
        let pattern = tiling(size: (W, H), relative: "parent", box(width: W, height: H, inner))
        place(top + left, dx: -ox, dy: oy, (it.shape)(pattern))
      }
    } else if type(it) == dictionary and it.at("k", default: none) == "group" {
      _draw-items(it.items, (list: nodes.list, i: i, links: nodes.links), ox, oy, W, H)
      i += it.at("nodes", default: 0)
    } else if type(it) == dictionary and it.at("k", default: none) == "mx" {
      let cells = it.rows.flatten().filter(c => c != none)
      _draw-items(cells, (list: nodes.list, i: i, links: nodes.links), ox, oy, W, H)
      i += it.nodes
    } else {
      place(top + left, dx: -ox, dy: oy, it)
    }
  }
}

// bbox: the geometry's extent in points (x0, y0, x1, y1), from the writer.
// baseline: for a picture inside text, the height (pt) put on the baseline.
#let rc-canvas(items, bbox: none, baseline: none) = context {
  let start = if bbox == none { (1e6pt, 1e6pt, -1e6pt, -1e6pt) } else { bbox.map(v => v * 1pt) }
  let acc = _lay-items(items, (box: start, nodes: (), names: (:), links: (:)))
  let (x0, y0, x1, y1) = acc.box
  if x0 > x1 { (x0, y0, x1, y1) = (0pt, 0pt, 0pt, 0pt) }
  let (W, H) = (x1 - x0, y1 - y0)
  let b = if baseline == none { 0pt } else if baseline == "center" { H / 2 } else { baseline * 1pt - y0 }
  box(width: W, height: H, baseline: b, _draw-items(items, (list: acc.nodes, i: 0, links: acc.links), x0, y1, W, H))
}
