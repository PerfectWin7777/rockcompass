"""The built-in PDF to SVG converter."""
import io
import re

import pytest

import rockcompass as rc
from rockcompass.render import pdf_svg

from .conftest import needs_latex


def stream(data: str, entries: str = "") -> str:
    return f"<< /Length {len(data.encode('latin-1'))} {entries}>>\nstream\n{data}\nendstream"


def make_pdf(content: str, resources: str = "<< >>", extra=()) -> bytes:
    """A one-page PDF, 100 x 80 pt; ``extra`` objects are numbered from 5."""
    objects = [
        "<< /Type /Catalog /Pages 2 0 R >>",
        "<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
        f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 100 80] /Resources {resources} /Contents 4 0 R >>",
        stream(content),
        *extra,
    ]
    out = io.BytesIO()
    out.write(b"%PDF-1.5\n")
    offsets = []
    for number, body in enumerate(objects, start=1):
        offsets.append(out.tell())
        out.write(f"{number} 0 obj\n{body}\nendobj\n".encode("latin-1"))
    xref = out.tell()
    out.write(f"xref\n0 {len(objects) + 1}\n0000000000 65535 f \n".encode())
    for offset in offsets:
        out.write(f"{offset:010d} 00000 n \n".encode())
    out.write(f"trailer\n<< /Size {len(objects) + 1} /Root 1 0 R >>\nstartxref\n{xref}\n%%EOF\n".encode())
    return out.getvalue()


def test_page_size_and_flip():
    svg = pdf_svg.convert(make_pdf("0 0 1 rg 10 10 30 20 re f"))
    assert 'width="100pt" height="80pt" viewBox="0 0 100 80"' in svg
    assert 'matrix(1 0 0 -1 0 80)' in svg
    assert 'fill="#0000ff"' in svg


def test_stroke_style():
    svg = pdf_svg.convert(make_pdf("1 0 0 RG 2 w 1 J 1 j [3 1] 0 d 0 0 m 50 50 l S"))
    path = re.search(r"<path [^>]*50 50[^>]*>", svg).group(0)
    for attribute in ('stroke="#ff0000"', 'stroke-width="2"', 'stroke-linecap="round"',
                      'stroke-linejoin="round"', 'stroke-dasharray="3 1"', 'fill="none"'):
        assert attribute in path


def test_clip_applies_after_the_painting_operator():
    svg = pdf_svg.convert(make_pdf("0 0 50 50 re W n 0 g 0 0 100 80 re f"))
    assert "<clipPath" in svg
    group = svg.index('<g clip-path="url(#')
    assert svg.index("H100V80") > group


def test_transparency():
    svg = pdf_svg.convert(make_pdf("/a gs 1 0 0 rg 0 0 10 10 re f",
                                   "<< /ExtGState << /a << /ca 0.4 /CA 0.6 >> >> >>"))
    assert 'fill-opacity="0.4"' in svg


def test_uncoloured_tiling_pattern_is_drawn_as_tiles():
    pattern = stream("0 0 m 4 4 l S", "/Type /Pattern /PatternType 1 /PaintType 2 /TilingType 1 "
                                      "/BBox [0 0 4 4] /XStep 4 /YStep 4 /Resources << >>")
    svg = pdf_svg.convert(make_pdf(
        "/P cs 0 0.5 0 /H scn 10 10 40 20 re f",
        "<< /ColorSpace << /P [/Pattern /DeviceRGB] >> /Pattern << /H 5 0 R >> >>",
        [pattern]))
    assert "<pattern" not in svg
    assert svg.count("<use") >= 50  # one per tile over the 40 x 20 area
    assert 'stroke="#008000"' in svg  # the colour given with scn


def test_axial_and_radial_shadings():
    axial = ("<< /ShadingType 2 /ColorSpace /DeviceRGB /Coords [0 0 100 0] "
             "/Function << /FunctionType 2 /Domain [0 1] /C0 [1 0 0] /C1 [0 0 1] /N 1 >> >>")
    radial = ("<< /ShadingType 3 /ColorSpace /DeviceGray /Coords [50 40 0 50 40 30] "
              "/Function << /FunctionType 2 /Domain [0 1] /C0 [1] /C1 [0] /N 1 >> >>")
    svg = pdf_svg.convert(make_pdf("q /A sh Q q /R sh Q", f"<< /Shading << /A {axial} /R {radial} >> >>"))
    assert "<linearGradient" in svg and "<radialGradient" in svg
    assert 'stop-color="#ff0000"' in svg and 'stop-color="#0000ff"' in svg
    # without /Extend nothing is painted beyond the ends
    assert svg.count('stop-opacity="0"') == 3
    half = radial.replace("/Coords", "/Extend [true false] /Coords")
    svg = pdf_svg.convert(make_pdf("q /R sh Q", f"<< /Shading << /R {half} >> >>"))
    assert svg.count('stop-opacity="0"') == 1
    extended = radial.replace("/Coords", "/Extend [true true] /Coords")
    svg = pdf_svg.convert(make_pdf("q /R sh Q", f"<< /Shading << /R {extended} >> >>"))
    assert 'stop-opacity="0"' not in svg


def test_stitching_function():
    fn = ("<< /FunctionType 3 /Domain [0 1] /Bounds [0.5] /Encode [0 1 0 1] /Functions ["
          "<< /FunctionType 2 /Domain [0 1] /C0 [0] /C1 [1] /N 1 >> "
          "<< /FunctionType 2 /Domain [0 1] /C0 [1] /C1 [0] /N 1 >> ] >>")
    from pypdf import PdfReader

    reader = PdfReader(io.BytesIO(make_pdf("", f"<< /F {fn} >>")))
    function = reader.pages[0]["/Resources"]["/F"]
    assert pdf_svg.eval_function(function, [0.25]) == pytest.approx([0.5])
    assert pdf_svg.eval_function(function, [0.75]) == pytest.approx([0.5])


def test_postscript_calculator_function():
    program = b"{ dup 0.5 lt { 2 mul } { 1 exch sub 2 mul } ifelse dup 0.3 mul exch }"
    assert pdf_svg.run_calculator(program, [0.25]) == pytest.approx([0.15, 0.5])
    assert pdf_svg.run_calculator(program, [0.75]) == pytest.approx([0.15, 0.5])
    assert pdf_svg.run_calculator(b"{ 3 1 roll sub exch 1 index }", [1, 2, 3]) == pytest.approx([-1, 3, -1])


def test_form_xobject_is_clipped_to_its_box():
    form = stream("0 0 1 rg 0 0 100 100 re f", "/Type /XObject /Subtype /Form /BBox [0 0 10 10]")
    svg = pdf_svg.convert(make_pdf("q 1 0 0 1 20 20 cm /X Do Q", "<< /XObject << /X 5 0 R >> >>", [form]))
    assert "H10V10" in svg and 'fill="#0000ff"' in svg


@needs_latex
def test_text_becomes_glyph_outlines():
    pdf = rc.draw("sign", rc.examples("sign")["hatched_domain"]).pdf()
    svg = pdf_svg.convert(pdf)
    assert "<text" not in svg
    assert re.search(r'<path id="g\d+-\d+" d="M', svg)
    assert "<use" in svg


@needs_latex
def test_svg_matches_the_pdf():
    """Rendered side by side, the SVG and the PDF agree pixel for pixel (within blur)."""
    cairosvg = pytest.importorskip("cairosvg")
    import pypdfium2
    from PIL import Image, ImageChops, ImageFilter

    spec = rc.examples("sign")["hatched_domain"]
    pdf = rc.draw("sign", spec).pdf()
    reference = pypdfium2.PdfDocument(pdf)[0].render(scale=2, fill_color=(255, 255, 255, 255)).to_pil().convert("L")
    png = cairosvg.svg2png(bytestring=pdf_svg.convert(pdf).encode(), output_width=reference.width,
                           output_height=reference.height, background_color="white")
    drawn = Image.open(io.BytesIO(png)).convert("L")
    blur = ImageFilter.GaussianBlur(1.5)
    bad = ImageChops.difference(reference.filter(blur), drawn.filter(blur)).point(lambda v: 255 if v > 70 else 0)
    ink = reference.point(lambda v: 255 if v < 200 else 0).histogram()[255]
    assert bad.histogram()[255] <= 0.01 * ink


def _broken(pdf):
    raise ValueError("unreadable")


def test_auto_falls_back_to_an_external_converter(monkeypatch):
    from rockcompass.render import vector

    calls = []

    def fake_external(pdf, timeout=60, converter="auto"):
        if converter == "external":
            calls.append(converter)
            return "<svg>external</svg>"
        return real(pdf, timeout=timeout, converter=converter)

    real = vector.pdf_to_svg
    monkeypatch.setattr(pdf_svg, "convert", _broken)
    monkeypatch.setattr(vector, "external_converters", lambda: ["dvisvgm"])
    monkeypatch.setattr(vector, "pdf_to_svg", fake_external)
    with pytest.warns(RuntimeWarning, match="Falling back to dvisvgm"):
        assert real(make_pdf("0 0 m 10 10 l S")) == "<svg>external</svg>"
    assert calls == ["external"]


def test_auto_without_external_converter_reports_the_builtin_error(monkeypatch):
    from rockcompass.render import vector

    monkeypatch.setattr(pdf_svg, "convert", _broken)
    monkeypatch.setattr(vector, "external_converters", lambda: [])
    with pytest.raises(rc.RockCompassError, match="unreadable"):
        vector.pdf_to_svg(make_pdf("0 0 m 10 10 l S"))
    with pytest.raises(rc.RockCompassError, match="unreadable"):
        vector.pdf_to_svg(make_pdf("0 0 m 10 10 l S"), converter="builtin")


def test_unknown_converter_is_refused():
    from rockcompass.render import vector

    with pytest.raises(rc.RockCompassError, match="Unknown SVG converter"):
        vector.pdf_to_svg(make_pdf("0 0 m 10 10 l S"), converter="inkscape")


def test_engine_safe_writes_symbols_as_commands():
    from rockcompass.render.escape import engine_safe
    from rockcompass.render.preamble import build_document

    assert engine_safe("L 50×50×5, 12°") == r"L 50\ensuremath{\times}50\ensuremath{\times}5, 12\ensuremath{^{\circ}}"
    assert engine_safe("Yaoundé, Ø 12") == "Yaoundé, Ø 12"
    assert engine_safe("Straße, Łódź") == r"Stra\ss{}e, \L{}ód\'{z}"
    assert engine_safe(r"\draw (0,0) -- (1,1);") == r"\draw (0,0) -- (1,1);"
    document = build_document("a × b")
    assert "×" not in document.split(r"\begin{document}")[1]
