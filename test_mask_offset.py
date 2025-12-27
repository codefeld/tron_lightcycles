"""Test to understand mask offset calculations with rotated sprites."""
import pygame
import math

pygame.init()

# Create a simple test sprite (horizontal rectangle)
sprite = pygame.Surface((40, 20), pygame.SRCALPHA)
sprite.fill((255, 255, 255, 255))

print("Original sprite size:", sprite.get_width(), "x", sprite.get_height())
print()

# Test rotations
for angle in [0, 90, 180, 270]:
    rotated = pygame.transform.rotate(sprite, angle)
    print(f"Rotation {angle}°:")
    print(f"  Rotated size: {rotated.get_width()} x {rotated.get_height()}")

    # Create rect centered at (100, 100)
    rect = rotated.get_rect(center=(100, 100))
    print(f"  Rect at center (100, 100): left={rect.left}, top={rect.top}, right={rect.right}, bottom={rect.bottom}")
    print(f"  Rect size: {rect.width} x {rect.height}")
    print()
