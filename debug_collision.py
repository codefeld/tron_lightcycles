"""Debug script to visualize collision detection for up/down vs left/right."""
import pygame
import math

pygame.init()

# Test parameters
SCREEN_WIDTH = 600
SCREEN_HEIGHT = 400
BLOCK_SIZE = 5
SPRITE_WIDTH = 30
SPRITE_HEIGHT = 15
BACK_MARGIN = 4

# Create screen
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Collision Debug")

# Create bike sprite (horizontal rectangle)
bike_sprite = pygame.Surface((SPRITE_WIDTH, SPRITE_HEIGHT), pygame.SRCALPHA)
bike_sprite.fill((100, 150, 255, 255))  # Blue

# Direction vectors
dirs = {
    "RIGHT": (1, 0),
    "LEFT": (-1, 0),
    "DOWN": (0, 1),
    "UP": (0, -1)
}

def draw_collision_test(pos_back, direction, obstacle_pos):
    """Draw a bike approaching an obstacle and show collision detection."""
    screen.fill((20, 20, 30))

    dx, dy = direction

    # Calculate bike center (same logic as blit_bike_with_front_at)
    back_center_x = pos_back[0] + 2
    back_center_y = pos_back[1] + 2

    rad = math.atan2(-dy, dx)
    angle_deg = math.degrees(rad)

    local_center = pygame.math.Vector2((SPRITE_WIDTH/2 - BACK_MARGIN, 0))
    rotated_center = local_center.rotate(-angle_deg)

    center_x = back_center_x + rotated_center.x
    center_y = back_center_y + rotated_center.y

    # Draw rotated bike
    rotated_sprite = pygame.transform.rotate(bike_sprite, angle_deg)
    bike_rect = rotated_sprite.get_rect(center=(center_x, center_y))
    screen.blit(rotated_sprite, bike_rect)

    # Draw bike rect outline
    pygame.draw.rect(screen, (0, 255, 0), bike_rect, 2)

    # Draw back position marker
    pygame.draw.circle(screen, (255, 0, 0), (int(back_center_x), int(back_center_y)), 3)

    # Draw center marker
    pygame.draw.circle(screen, (255, 255, 0), (int(center_x), int(center_y)), 3)

    # Draw obstacle
    obstacle_rect = pygame.Rect(obstacle_pos[0], obstacle_pos[1], 20, 20)
    pygame.draw.rect(screen, (255, 100, 100), obstacle_rect)

    # Draw mask outline
    rotated_mask = pygame.mask.from_surface(rotated_sprite)
    try:
        outline = rotated_mask.outline()
        outline_points = [(bike_rect.left + px, bike_rect.top + py) for px, py in outline]
        if len(outline_points) > 1:
            pygame.draw.lines(screen, (255, 255, 255), True, outline_points, 1)
    except:
        pass

    # Show offset calculation
    offset = (int(obstacle_pos[0] - bike_rect.left), int(obstacle_pos[1] - bike_rect.top))

    # Draw info text
    font = pygame.font.Font(None, 24)
    info_lines = [
        f"Direction: {direction}",
        f"Angle: {angle_deg:.1f}°",
        f"Back center: ({back_center_x:.1f}, {back_center_y:.1f})",
        f"Sprite center: ({center_x:.1f}, {center_y:.1f})",
        f"Bike rect: left={bike_rect.left}, top={bike_rect.top}",
        f"Bike rect size: {bike_rect.width}x{bike_rect.height}",
        f"Offset to obstacle: {offset}"
    ]

    y_pos = 10
    for line in info_lines:
        text = font.render(line, True, (255, 255, 255))
        screen.blit(text, (10, y_pos))
        y_pos += 25

    pygame.display.flip()

# Test cases
test_cases = [
    ("RIGHT", (100, 200), (150, 200)),  # Horizontal - obstacle in front
    ("DOWN", (300, 50), (300, 100)),    # Vertical - obstacle below
]

current_test = 0
clock = pygame.time.Clock()
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                current_test = (current_test + 1) % len(test_cases)
            elif event.key == pygame.K_ESCAPE:
                running = False

    direction_name, bike_pos, obstacle_pos = test_cases[current_test]
    direction = dirs[direction_name]

    draw_collision_test(bike_pos, direction, obstacle_pos)
    clock.tick(10)

pygame.quit()
