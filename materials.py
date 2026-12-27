"""Material estimates for home projects (US units). Estimates only."""
from math import ceil


def paint_gallons(length, width, height, coats=2, openings=0, coverage=350):
    """Room walls in feet. openings = door and window area in sq ft."""
    wall_area = 2 * (length + width) * height - openings
    return wall_area * coats / coverage


def cubic_yards(length, width, depth_inches, waste=0.0):
    """For mulch or concrete. length and width in feet."""
    return length * width * depth_inches / 12 / 27 * (1 + waste)


def concrete_bags(yards, bag_lb=80):
    """Typical yield: 80 lb = 0.60 cu ft, 60 lb = 0.45 cu ft."""
    return ceil(round(yards * 27 / {80: 0.60, 60: 0.45}[bag_lb], 6))


def tiles(length, width, tile_length_in, tile_width_in, waste=0.10):
    area_sq_in = length * width * 144
    return ceil(round(area_sq_in * (1 + waste) / (tile_length_in * tile_width_in), 6))


if __name__ == "__main__":
    print(f"Paint, 12x10 ft room, 8 ft walls: {paint_gallons(12, 10, 8):.2f} gallons")
    print(f"Mulch, 20x5 ft bed, 3 in deep: {cubic_yards(20, 5, 3):.2f} cubic yards")
    slab = cubic_yards(10, 10, 4, waste=0.10)
    print(f"Concrete, 10x10 ft slab, 4 in: {slab:.2f} cubic yards or {concrete_bags(slab)} bags (80 lb)")
    print(f"Tiles, 10x8 ft floor, 12x12 in: {tiles(10, 8, 12, 12)} tiles")
