"""Make the step-by-step highlights of the TRACE diagram for the provider tutorial.

The diagram is one slide of a Google Slides deck, exported twice into assets/:
as SVG (the picture) and as PPTX (the same slide's shapes, with their text and
positions). The SVG is rendered to PNG; the PPTX tells where each part of the
diagram is. Each output is a copy of the diagram in which one or more regions
stay sharp and framed, and the rest is blurred and faded. Run from anywhere:

    python3 scripts/make_tutorial_highlights.py

Needs Pillow, python-pptx and rsvg-convert (librsvg).

A region is named by the text of a shape in the diagram, such as a stage's
fingerprint ("a2e45c"), and covers that shape and everything stacked above
it: a stage's whole column, or a performance's box and its icon. A shape's
box in the PPTX can be larger or smaller than what it draws (text can run
past its box), so each region is then fitted to the drawing in and just
around it, leaving out other shapes and the outer outline. After a redraw, only the texts below need to match the slide.

The slide's performance box describes a Stata run. The tutorial's job is an R
script, so that box's text is replaced with the R version, memory, CPUs and
run time measured when the tutorial's workflow was run, read from RUNINFO.
"""

import io
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont
from pptx import Presentation
from pptx.enum.dml import MSO_FILL
from pptx.enum.shapes import MSO_SHAPE_TYPE

ROOT = Path(__file__).resolve().parent.parent
SVG = ROOT / "assets" / "SLIDE9 SIVACOR-PDaSP-Diagrams.svg"
PPTX = ROOT / "assets" / "SIVACOR-PDaSP-Diagrams-2026-12-08.pptx"
RUNINFO = ROOT / "assets" / "provider-tutorial-run.txt"
OUTDIR = ROOT / "figs" / "tutorial"

# Parts of the diagram, by the text of their anchor shape. "stack" also takes
# in the shapes stacked above the anchor. A third value lets the region reach
# that far (EMU) past its shapes, for text that runs past its box.
REGIONS = {
    "trs": ("Transparent Research System", "shape"),
    "certification": ("certification", "shape", 6 * 12700),
    "tro": ("TRO", "stack"),
    "arrangement0": ("a2e45c", "stack"),
    "arrangement1": ("1fa5ee", "stack"),
    "arrangement2": ("9f58a1", "stack"),
    "run": ("Stata", "stack"),
    "run-env": ("Stata", "shape"),
    "removal": ("Disclosure", "stack"),
    "removal-env": ("Disclosure", "shape"),
}

# One image per tutorial step: file name -> groups of regions. Regions in one
# group share a frame; each group gets its own.
STEPS = {
    "overview": [],
    "trs-environment": [["trs"]],
    "trs-certificate": [["certification"]],
    "arrangement0": [["arrangement0"]],
    "run": [["run"]],
    "arrangement1": [["arrangement1"]],
    "removal": [["removal"]],
    "arrangement2": [["arrangement2"]],
    "composition": [["arrangement0"], ["arrangement1"], ["arrangement2"]],
    "performances": [["run-env"], ["removal-env"]],
    "tro": [["tro"]],
    "publish": [["tro"], ["certification"]],
}

WIDTH = 1400              # output width in pixels
BLUR = 6                  # blur radius, in output pixels
FADE = 0.55               # share of white mixed into the out-of-focus parts
FRAME = (0, 122, 135)     # teal, close to the diagram's outer outline
FRAME_WIDTH = 4
PAD = 16                  # space between a region and its frame
MARGIN = PAD + 2 * FRAME_WIDTH  # around the outer outline when cropping, so frames fit

# The performance box whose text is replaced, by its text in the slide.
PERFORMANCE = "Stata"


def text_of(shape):
    """All text in a shape, including the shapes of a group."""
    if shape.shape_type == MSO_SHAPE_TYPE.GROUP:
        return " ".join(text_of(s) for s in shape.shapes)
    return shape.text_frame.text if shape.has_text_frame else ""


def grow(b, d):
    return (b[0] - d, b[1] - d, b[2] + d, b[3] + d)


def box(shape):
    return (shape.left, shape.top, shape.left + shape.width, shape.top + shape.height)


def stroke(shape):
    """A shape's line width (EMU); 0 for pictures and groups."""
    try:
        return shape.line.width
    except AttributeError:
        return 0


def stroked_box(shape):
    """A shape's box, widened by its line, which is drawn across the edge."""
    return grow(box(shape), stroke(shape))


def union(boxes):
    l, t, r, b = zip(*boxes)
    return (min(l), min(t), max(r), max(b))


def find_slide(prs):
    """The slide that carries every anchor text."""
    anchors = {spec[0] for spec in REGIONS.values()}
    for slide in prs.slides:
        texts = " ".join(text_of(s) for s in slide.shapes)
        if all(a in texts for a in anchors):
            return slide
    raise SystemExit(f"No slide in {PPTX.name} carries all of: {sorted(anchors)}")


def regions(slide):
    """Region name -> (box, anchor, member shapes); boxes in slide units (EMU)."""
    shapes = list(slide.shapes)
    found = {}
    for name, (text, kind, *_) in REGIONS.items():
        matches = [s for s in shapes if text in text_of(s)]
        # The smallest shape with the text: "TRO" also occurs in longer labels.
        anchor = min(matches, key=lambda s: s.width * s.height)
        if kind == "shape":
            found[name] = (box(anchor), anchor, [anchor])
            continue
        # Shapes above the anchor, centred within its width, and not much wider
        # than it (which leaves out the TRS band and the outer outline).
        l, t, r, _ = box(anchor)
        stack = [
            s for s in shapes
            if l <= s.left + s.width / 2 <= r
            and s.top < t
            and s.width <= 1.5 * anchor.width
        ]
        found[name] = (union([box(s) for s in stack + [anchor]]), anchor, stack + [anchor])
    return found


def outline(slide):
    """The diagram's outer outline, the largest shape on the slide.

    Returns its box, line width and corner radius (a rounded rectangle's first
    adjustment is the radius as a share of its shorter side).
    """
    shape = max(slide.shapes, key=lambda s: s.width * s.height)
    radius = shape.adjustments[0] * min(shape.width, shape.height)
    return shape, shape.line.width, radius


def overlap(a, b):
    """Whether two boxes share some area."""
    return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]


def reach(name):
    spec = REGIONS[name]
    return spec[2] if len(spec) > 2 else 0


def exclusions(slide, where, name, frame_shape):
    """Boxes whose drawing does not belong to region `name`.

    These are the anchors of the other regions, and every other shape that
    lies outside the region. Shapes that only touch its edge are outside.
    """
    region, anchor, members = where[name]
    out = [stroked_box(a) for n, (_, a, _) in where.items()
           if n != name and a.shape_id != anchor.shape_id]
    member_ids = {m.shape_id for m in members}
    for s in slide.shapes:
        if s.shape_id in member_ids or s.shape_id == frame_shape.shape_id:
            continue
        if not overlap(box(s), grow(region, -max(reach(name), stroke(s)))):
            out.append(stroked_box(s))
    return out


def tighten(base, region, others, interior, radius):
    """Shrink `region` (pixels) to the drawing in it.

    Pixels in `others` (other regions' anchors) and outside `interior` (the
    outer outline, less its line) do not count.
    """
    allowed = Image.new("L", base.size, 0)
    draw = ImageDraw.Draw(allowed)
    draw.rectangle(region, fill=255)
    for o in others:
        draw.rectangle(o, fill=0)
    keep = Image.new("L", base.size, 0)
    ImageDraw.Draw(keep).rounded_rectangle(interior, radius=radius, fill=255)
    allowed = Image.composite(allowed, keep, keep)  # zero outside the interior
    ink = base.convert("L").point(lambda v: 255 if v < 235 else 0)
    found = Image.composite(ink, allowed, allowed).getbbox()
    return found or region


def render(slide_width_emu, crop):
    """The SVG (the whole slide) as a PNG, cropped to `crop` (EMU).

    Returns the image and the scale from EMU to its pixels.
    """
    l, t, r, b = crop
    # Render the full slide at the scale that gives the crop the output width.
    scale = WIDTH / (r - l)
    full = round(slide_width_emu * scale)
    png = subprocess.run(
        ["rsvg-convert", "-w", str(full), "-b", "white", str(SVG)],
        check=True, capture_output=True,
    ).stdout
    img = Image.open(io.BytesIO(png)).convert("RGB")
    cropped = img.crop(tuple(round(v * scale) for v in (l, t, r, b)))
    return cropped, scale


def run_lines():
    """The performance box's new text, from the measured run."""
    info = {}
    for line in RUNINFO.read_text(encoding="utf-8").splitlines():
        if line and not line.startswith("#"):
            key, _, value = line.partition("=")
            info[key] = value
    seconds = int(info["seconds"])
    return [
        f"R {info['r_version']}",
        f"{round(int(info['mem_kb']) / 1024**2)}GB",
        f"{info['cpus']} CPU",
        f"{seconds // 3600:02d}:{seconds % 3600 // 60:02d}:{seconds % 60:02d}",
    ]


def font_file(name):
    """The installed font that fontconfig uses for `name`."""
    return subprocess.run(
        ["fc-match", "-f", "%{file}", name], check=True, capture_output=True, text=True,
    ).stdout


def relabel(base, shape, lines, to_px, scale):
    """Replace the text drawn in `shape` with `lines`, in the shape's own font."""
    run = shape.text_frame.paragraphs[0].runs[0]
    font = ImageFont.truetype(font_file(run.font.name), round(run.font.size * scale))
    fill = "white"              # an unfilled box shows the white slide
    if shape.fill.type == MSO_FILL.SOLID:
        fill = "#" + str(shape.fill.fore_color.rgb)
    inner = to_px(grow(box(shape), -stroke(shape)))
    draw = ImageDraw.Draw(base)
    draw.rectangle(inner, fill=fill)
    cx = (inner[0] + inner[2]) / 2
    cy = (inner[1] + inner[3]) / 2
    draw.multiline_text((cx, cy), "\n".join(lines), font=font, fill="black",
                        anchor="mm", align="center", spacing=round(font.size * 0.25))


def highlight(base, frames):
    if not frames:
        return base
    white = Image.new("RGB", base.size, "white")
    background = Image.blend(base.filter(ImageFilter.GaussianBlur(BLUR)), white, FADE)
    mask = Image.new("L", base.size, 0)
    padded = [(l - PAD, t - PAD, r + PAD, b + PAD) for l, t, r, b in frames]
    for f in padded:
        ImageDraw.Draw(mask).rounded_rectangle(f, radius=18, fill=255)
    out = Image.composite(base, background, mask)
    draw = ImageDraw.Draw(out)
    for f in padded:
        draw.rounded_rectangle(f, radius=18, outline=FRAME, width=FRAME_WIDTH)
    return out


def main():
    prs = Presentation(PPTX)
    slide = find_slide(prs)
    frame_shape, line, corner = outline(slide)
    l, t, r, b = box(frame_shape)
    pad = MARGIN * (r - l) / WIDTH
    crop = (l - pad, t - pad, r + pad, b + pad)
    base, scale = render(prs.slide_width, crop)

    def to_px(emu_box):
        return tuple(round((v - o) * scale) for v, o in zip(emu_box, crop[:2] * 2))

    where = regions(slide)
    performance = next(s for s in slide.shapes
                       if s.has_text_frame and PERFORMANCE in s.text_frame.text)
    relabel(base, performance, run_lines(), to_px, scale)

    inset = 2 * line
    interior = to_px((l + inset, t + inset, r - inset, b - inset))
    radius = round((corner - inset) * scale)
    tight = {}
    for name, (region, _, _) in where.items():
        others = [to_px(o) for o in exclusions(slide, where, name, frame_shape)]
        tight[name] = tighten(base, to_px(grow(region, reach(name))), others, interior, radius)

    OUTDIR.mkdir(exist_ok=True)
    for name, groups in STEPS.items():
        frames = [union([tight[r] for r in group]) for group in groups]
        highlight(base, frames).save(OUTDIR / f"{name}.png", optimize=True)
        print(OUTDIR.relative_to(ROOT) / f"{name}.png")


if __name__ == "__main__":
    main()
