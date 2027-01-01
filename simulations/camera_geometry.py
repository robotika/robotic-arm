"""Plan a Matty floor visibility test. All lengths in mm, pitch positive down."""

import argparse
import json
import math
from pathlib import Path
from xml.sax.saxutils import escape


def read_angles(path):
    data = json.loads(path.read_text())
    rgb = dict(data["eeprom"]["cameraData"])[0]
    left = data["queried"]["left_intrinsics_640x400"]

    def lower_angle(matrix, height):
        _, fy, cy = matrix[1]
        if not (fy > 0 and 0 < cy < height - 1):
            raise ValueError("Invalid vertical intrinsics")
        return math.degrees(math.atan((height - 1 - cy) / fy))

    return lower_angle(rgb["intrinsicMatrix"], rgb["height"]), lower_angle(left, 400)


def floor_limit(height, angle, edges=()):
    """Distance from lens plumb line to ground along the lowest clear ray."""
    if not (height > 0 and 0 < angle < 90):
        raise ValueError("Need positive height and lower ray between 0 and 90 degrees")
    distance = height / math.tan(math.radians(angle))
    for x, z in edges:
        if not (x >= 0 and 0 <= z < height):
            raise ValueError("Edges need forward distance >= 0 and height below lens")
        distance = max(distance, x * height / (height - z))
    return distance


def diagram(path, label, rows, height, setback, edges):
    """Draw four equal-scale side views with the lens plumb line at x=0."""
    span = max(1500, setback + 100, *(d for _, rgb, left in rows for d in (rgb, left)))
    scale = min(900 / span, 164 / height)
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 1020">',
           '<rect width="100%" height="100%" fill="#f7fafc"/>',
           '<g font-family="sans-serif" font-size="16" fill="#20354b">',
           f'<text x="32" y="35" font-size="23">{escape(label)} · estimated floor visibility</text>',
           f'<text x="32" y="65">Lens height {height:g} mm · distances from tape zero in mm · lower rays only</text>']
    for i, (pitch, rgb, left) in enumerate(rows):
        y = 273 + i * 230
        top = y - height * scale
        svg.append(f'<text x="25" y="{top+6}">{pitch:g}°</text>')
        svg.append(f'<path d="M120 {top} V{y} h{span*scale}" fill="none" stroke="#718096"/>')
        for x, z in edges:
            svg.append(f'<path d="M{120+x*scale} {y} v{-z*scale}" stroke="#718096" stroke-width="5"/>')
        for j, (name, d, color) in enumerate((("RGB", rgb, "#b44818"), ("Left", left, "#007775"))):
            end = 120 + d * scale
            svg.extend([f'<path d="M120 {top} L{end} {y}" stroke="{color}" stroke-width="3"/>',
                        f'<circle cx="{end}" cy="{y}" r="5" fill="{color}"/>',
                        f'<text x="830" y="{y-145+27*j}" fill="{color}">{name} · {d-setback:.0f} mm</text>'])
        svg.append(f'<circle cx="120" cy="{top}" r="7" fill="#20354b"/>')
        step = 250 * math.ceil(0.35 / scale)
        for mm in range(0, int(span - setback) + 1, step):
            x = 120 + (setback + mm) * scale
            svg.append(f'<text x="{x}" y="{y+25}" text-anchor="middle">{mm}</text>')
    path.write_text("\n".join(svg + ["</g></svg>"]) + "\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("calibration", type=Path)
    parser.add_argument("--height", type=float, default=290, help="Lens height (default 290)")
    parser.add_argument("--pitch", type=float, default=0, help="Initial downward angle in degrees")
    parser.add_argument("--setback", type=float, default=0, help="Tape zero forward of lens")
    parser.add_argument("--edge", type=float, nargs=2, action="append", default=[],
                        metavar=("FORWARD", "HEIGHT"), help="Opaque edge relative to lens plumb line")
    parser.add_argument("--svg", type=Path)
    args = parser.parse_args()
    try:
        if not (0 <= args.setback < math.inf and math.isfinite(args.height)):
            raise ValueError("Invalid setback or height")
        angles = read_angles(args.calibration)
        rows = []
        for i in range(4):
            pitch = args.pitch + i * 7.5
            rows.append((pitch, *(floor_limit(args.height, a + pitch, args.edge) for a in angles)))
        if args.svg:
            if args.svg.suffix.lower() != ".svg":
                raise ValueError("Choose an .svg output file")
            diagram(args.svg, args.calibration.stem, rows, args.height, args.setback, args.edge)
    except (OSError, KeyError, TypeError, IndexError, ValueError) as error:
        parser.error(f"Check calibration and geometry: {error}")
    print(f"Floor limits (mm from tape zero), height {args.height:g} mm, setback {args.setback:g} mm")
    print("Pitch     RGB    Left    Apple test marks (mm)")
    for pitch, rgb, left in rows:
        # Bracket both predicted boundaries with 50 mm tape marks.
        marks = {50 * (round((d - args.setback) / 50) + offset)
                 for d in (rgb, left) for offset in (-1, 0, 1)}
        print(f"{pitch:5.1f} {rgb-args.setback:7.0f} {left-args.setback:7.0f}    "
              + " ".join(str(x) for x in sorted(marks) if x > 0))


if __name__ == "__main__":
    main()
