"""Test to see if rotated mask outline extends beyond expected boundaries."""
import pygame
import math

pygame.init()

SPRITE_WIDTH = 30
SPRITE_HEIGHT = 15
bike_sprite = pygame.Surface((SPRITE_WIDTH, SPRITE_HEIGHT), pygame.SRCALPHA)
bike_sprite.fill((100, 150, 255, 255))

def test_mask_outline(direction, direction_name):
    """Check if the mask outline matches expectations."""
    dx, dy = direction
    back_margin = 4

    # Calculate rotation angle
    rad = math.atan2(-dy, dx)
    angle_deg = math.degrees(rad)

    # Rotate sprite
    rotated_sprite = pygame.transform.rotate(bike_sprite, angle_deg)
    rotated_mask = pygame.mask.from_surface(rotated_sprite)

    # Get mask bounds
    try:
        outline = rotated_mask.outline()
        if outline:
            min_x = min(p[0] for p in outline)
            max_x = max(p[0] for p in outline)
            min_y = min(p[1] for p in outline)
            max_y = max(p[1] for p in outline)

            mask_width = max_x - min_x + 1
            mask_height = max_y - min_y + 1

            print(f"\n{direction_name} (angle {angle_deg}°):")
            print(f"  Rotated sprite size: {rotated_sprite.get_width()} x {rotated_sprite.get_height()}")
            print(f"  Mask outline bounds: x=[{min_x}, {max_x}], y=[{min_y}, {max_y}]")
            print(f"  Mask content size: {mask_width} x {mask_height}")
            print(f"  Mask offset from sprite: min_x={min_x}, min_y={min_y}")

            # Check if there's padding
            sprite_w = rotated_sprite.get_width()
            sprite_h = rotated_sprite.get_height()
            left_padding = min_x
            right_padding = sprite_w - max_x - 1
            top_padding = min_y
            bottom_padding = sprite_h - max_y - 1

            print(f"  Padding: left={left_padding}, right={right_padding}, top={top_padding}, bottom={bottom_padding}")

            # For a bike moving right, the front is at the right edge
            # For a bike moving down, the front is at the bottom edge
            if direction_name == "RIGHT":
                print(f"  -> Front of bike is at x={max_x} (padding on right: {right_padding} pixels)")
            elif direction_name == "DOWN":
                print(f"  -> Front of bike is at y={max_y} (padding on bottom: {bottom_padding} pixels)")
            elif direction_name == "LEFT":
                print(f"  -> Front of bike is at x={min_x} (padding on left: {left_padding} pixels)")
            elif direction_name == "UP":
                print(f"  -> Front of bike is at y={min_y} (padding on top: {top_padding} pixels)")

    except Exception as e:
        print(f"\n{direction_name}: Error getting outline: {e}")

print("=" * 60)
print("Checking mask outlines for rotated bike sprites")
print("=" * 60)
print(f"Original sprite size: {SPRITE_WIDTH} x {SPRITE_HEIGHT}")

test_mask_outline((1, 0), "RIGHT")
test_mask_outline((0, 1), "DOWN")
test_mask_outline((-1, 0), "LEFT")
test_mask_outline((0, -1), "UP")

pygame.quit()
