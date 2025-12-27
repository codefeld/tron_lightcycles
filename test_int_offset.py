"""Test if int() truncation in offset calculation causes issues."""
import pygame
import math

pygame.init()

SPRITE_WIDTH = 30
SPRITE_HEIGHT = 15
bike_sprite = pygame.Surface((SPRITE_WIDTH, SPRITE_HEIGHT), pygame.SRCALPHA)
bike_sprite.fill((100, 150, 255, 255))

OBSTACLE_SIZE = 20
obstacle_surface = pygame.Surface((OBSTACLE_SIZE, OBSTACLE_SIZE))
obstacle_surface.fill((255, 255, 255))
obstacle_mask = pygame.mask.from_surface(obstacle_surface)

def test_offset_rounding(back_pos, direction, obstacle_pos, sprite_w=SPRITE_WIDTH):
    """Test how offset rounding affects collision detection."""
    back_margin = 4
    dx, dy = direction

    # Calculate back center
    back_center_x = back_pos[0] + 2
    back_center_y = back_pos[1] + 2

    # Calculate rotation angle
    rad = math.atan2(-dy, dx)
    angle_deg = math.degrees(rad)

    # Calculate sprite center
    local_center = pygame.math.Vector2((sprite_w/2 - back_margin, 0))
    rotated_center = local_center.rotate(-angle_deg)
    center_x = back_center_x + rotated_center.x
    center_y = back_center_y + rotated_center.y

    # Rotate sprite and create mask
    rotated_sprite = pygame.transform.rotate(bike_sprite, angle_deg)
    rotated_mask = pygame.mask.from_surface(rotated_sprite)

    # Get bike rect
    bike_rect = rotated_sprite.get_rect(center=(center_x, center_y))

    # Calculate offset with int() truncation (current code)
    offset_int = (int(obstacle_pos[0] - bike_rect.left), int(obstacle_pos[1] - bike_rect.top))

    # Calculate offset with rounding (potential fix)
    offset_round = (round(obstacle_pos[0] - bike_rect.left), round(obstacle_pos[1] - bike_rect.top))

    # Check overlap with both methods
    overlap_int = rotated_mask.overlap(obstacle_mask, offset_int)
    overlap_round = rotated_mask.overlap(obstacle_mask, offset_round)

    print(f"\nDirection: {direction}")
    print(f"  Back pos: {back_pos}")
    print(f"  Bike rect: left={bike_rect.left}, top={bike_rect.top}")
    print(f"  Obstacle: ({obstacle_pos[0]}, {obstacle_pos[1]})")
    print(f"  Offset (float): ({obstacle_pos[0] - bike_rect.left:.3f}, {obstacle_pos[1] - bike_rect.top:.3f})")
    print(f"  Offset (int): {offset_int}")
    print(f"  Offset (round): {offset_round}")
    print(f"  Overlap with int(): {overlap_int}")
    print(f"  Overlap with round(): {overlap_round}")
    if overlap_int != overlap_round:
        print(f"  *** DIFFERENCE DETECTED! ***")

print("=" * 60)
print("Testing different bike positions with fractional coordinates")
print("=" * 60)

# Test with fractional positions that might occur during binary search
test_cases = [
    ((73.999, 100), (1, 0), (100, 100)),  # RIGHT, almost at collision
    ((73.500, 100), (1, 0), (100, 100)),  # RIGHT, fractional position
    ((100, 73.999), (0, 1), (100, 100)),  # DOWN, almost at collision
    ((100, 73.500), (0, 1), (100, 100)),  # DOWN, fractional position
]

for back_pos, direction, obstacle_pos in test_cases:
    test_offset_rounding(back_pos, direction, obstacle_pos)

pygame.quit()
