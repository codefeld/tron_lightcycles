"""Test to identify the offset calculation bug for vertical bikes."""
import pygame
import math

pygame.init()

# Create a bike sprite (horizontal rectangle, like the actual game)
SPRITE_WIDTH = 30
SPRITE_HEIGHT = 15
bike_sprite = pygame.Surface((SPRITE_WIDTH, SPRITE_HEIGHT), pygame.SRCALPHA)
bike_sprite.fill((100, 150, 255, 255))

# Create an obstacle (solid square)
OBSTACLE_SIZE = 20
obstacle_surface = pygame.Surface((OBSTACLE_SIZE, OBSTACLE_SIZE))
obstacle_surface.fill((255, 255, 255))
obstacle_mask = pygame.mask.from_surface(obstacle_surface)

# Test function that mimics check_mask_collision_with_rect
def test_collision(back_pos, direction, obstacle_pos, sprite_w=SPRITE_WIDTH):
    """Test collision detection for a bike at back_pos moving in direction."""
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

    # Calculate offset to obstacle
    offset = (int(obstacle_pos[0] - bike_rect.left), int(obstacle_pos[1] - bike_rect.top))

    # Check overlap
    overlap = rotated_mask.overlap(obstacle_mask, offset)

    # Print detailed info
    print(f"\nDirection: {direction} (angle: {angle_deg:.1f}°)")
    print(f"  Back pos: {back_pos}")
    print(f"  Back center: ({back_center_x:.2f}, {back_center_y:.2f})")
    print(f"  Rotated center offset: ({rotated_center.x:.2f}, {rotated_center.y:.2f})")
    print(f"  Sprite center: ({center_x:.2f}, {center_y:.2f})")
    print(f"  Rotated sprite size: {rotated_sprite.get_width()}x{rotated_sprite.get_height()}")
    print(f"  Bike rect: left={bike_rect.left}, top={bike_rect.top}, right={bike_rect.right}, bottom={bike_rect.bottom}")
    print(f"  Obstacle: x={obstacle_pos[0]}, y={obstacle_pos[1]}, size={OBSTACLE_SIZE}x{OBSTACLE_SIZE}")
    print(f"  Offset: {offset}")
    print(f"  Overlap: {overlap}")

    return overlap is not None

# Test cases
print("=" * 60)
print("TEST 1: Bike moving RIGHT towards obstacle")
print("=" * 60)
# Bike at (100, 100), obstacle at (145, 100)
# The bike is 30 pixels wide, so front should be around 100 + 26 = 126
# Obstacle starts at 145, so there's ~19 pixels gap
test_collision((100, 100), (1, 0), (145, 100))

print("\n" + "=" * 60)
print("TEST 2: Bike moving DOWN towards obstacle")
print("=" * 60)
# Bike at (100, 100), obstacle at (100, 145)
# When rotated 90°, bike becomes 15x30, so front should be around 100 + 26 = 126
# Obstacle starts at 145, so there's ~19 pixels gap
test_collision((100, 100), (0, 1), (100, 145))

print("\n" + "=" * 60)
print("TEST 3: Bike moving RIGHT - just touching obstacle")
print("=" * 60)
# Bike at (100, 100), front at ~126, obstacle at 126
test_collision((100, 100), (1, 0), (126, 100))

print("\n" + "=" * 60)
print("TEST 4: Bike moving DOWN - just touching obstacle")
print("=" * 60)
# Bike at (100, 100), front at ~126, obstacle at 126
test_collision((100, 100), (0, 1), (100, 126))

print("\n" + "=" * 60)
print("TEST 5: Bike moving RIGHT - overlapping obstacle by 5 pixels")
print("=" * 60)
test_collision((100, 100), (1, 0), (120, 100))

print("\n" + "=" * 60)
print("TEST 6: Bike moving DOWN - overlapping obstacle by 5 pixels")
print("=" * 60)
test_collision((100, 100), (0, 1), (100, 120))

pygame.quit()
