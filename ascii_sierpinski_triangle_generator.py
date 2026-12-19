# Sierpinski Triangle ASCII Generator
# Two classic constructions of the same fractal, rendered as text.
import random

def pascal_triangle(rows):
    triangle = [[1]]
    for _ in range(1, rows):
        prev = triangle[-1]
        row = [1]
        for i in range(len(prev) - 1):
            row.append(prev[i] + prev[i + 1])
        row.append(1)
        triangle.append(row)
    return triangle

def render_pascal(rows=32, char="#"):
    lines = []
    for row in pascal_triangle(rows):
        cells = [char if value % 2 == 1 else " " for value in row]
        lines.append(" ".join(cells).center(rows * 2 - 1))
    return lines

def odd_count(rows):
    # Number of odd entries in first `rows` Pascal rows.
    return sum(1 for row in pascal_triangle(rows) for v in row if v % 2)

def chaos_game(width=63, height=32, points=4000, seed=7, char="."):
    rng = random.Random(seed)
    corners = [(width // 2, 0), (0, height - 1), (width - 1, height - 1)]
    grid = [[" "] * width for _ in range(height)]
    x, y = width // 2, height // 2
    plotted = 0
    for step in range(points):
        cx, cy = corners[rng.randrange(3)]
        x = (x + cx) // 2
        y = (y + cy) // 2
        if step > 20:
            grid[y][x] = char
            plotted += 1
    return ["".join(row).rstrip() for row in grid], plotted

def density(lines):
    filled = sum(1 for line in lines for ch in line if ch != " ")
    total = sum(len(line) for line in lines) or 1
    return filled, round(100 * filled / total, 2)

def frame(title, lines):
    width = max((len(line) for line in lines), default=0)
    border = "+" + "-" * (width + 2) + "+"
    body = ["| " + line.ljust(width) + " |" for line in lines]
    return [title, border] + body + [border]

def sierpinski_rows_power_of_two(power):
    # Rows 0..2**power-1 contain exactly 3**power odd entries.
    rows = 2 ** power
    return rows, odd_count(rows), 3 ** power


def export_text(lines, border_char="="):
    # Wrap rendered lines in a plain-text export block.
    width = max((len(line) for line in lines), default=0)
    rule = border_char * width
    return [rule] + [line.ljust(width) for line in lines] + [rule]

def symmetry_score(lines):
    # Fraction of filled cells mirrored by a filled cell opposite.
    filled = mirrored = 0
    for line in lines:
        width = len(line)
        for i, ch in enumerate(line):
            if ch != " ":
                filled += 1
                if width - 1 - i < width and line[width - 1 - i] != " ":
                    mirrored += 1
    return round(mirrored / max(1, filled), 3)

def main():
    pascal = render_pascal(32)
    print("\n".join(frame("Pascal parity (32 rows)", pascal)))
    print("Filled cells:", density(pascal))
    chaos, plotted = chaos_game()
    print("\n".join(frame("Chaos game (4000 points)", chaos)))
    print("Plotted:", plotted, "Filled cells:", density(chaos))
    for power in range(1, 7):
        rows, odds, expected = sierpinski_rows_power_of_two(power)
        print(f"rows={rows:3} odd entries={odds:4} 3^{power}={expected}")
    print("Fractal dimension log(3)/log(2) =", round(1.5849625, 6))

    print("Pascal symmetry score:", symmetry_score(pascal))

if __name__ == "__main__":
    main()
