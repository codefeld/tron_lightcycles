"""Test binary search convergence for collision detection."""

def binary_search_sim(start_safe, start_collide, would_collide_func):
    """Simulate the binary search used in step_move_player."""
    safe = start_safe
    collide = start_collide

    print(f"Initial: safe={safe:.6f}, collide={collide:.6f}")
    print(f"  would_collide(safe)={would_collide_func(safe)}, would_collide(collide)={would_collide_func(collide)}")

    for i in range(10):
        mid = (safe + collide) / 2
        print(f"\nIteration {i+1}: mid={mid:.6f}")

        if would_collide_func(mid):
            print(f"  Mid collides, moving collide from {collide:.6f} to {mid:.6f}")
            collide = mid
        else:
            print(f"  Mid is safe, moving safe from {safe:.6f} to {mid:.6f}")
            safe = mid

    print(f"\nFinal: safe={safe:.6f}")
    print(f"  would_collide(safe)={would_collide_func(safe)}")
    print(f"  Distance between safe and collide: {collide - safe:.6f}")

    return safe

# Test case: obstacle at position 100, bike mask extends to some position
# Let's say the bike's front pixel is at position bike_pos + 26 (for sprite_width 30, back_margin 4)
# And the obstacle starts at 100

def make_collision_func(obstacle_start, bike_front_offset):
    """Create a collision function for testing."""
    def would_collide(bike_back_pos):
        bike_front = bike_back_pos + bike_front_offset
        # Simplified: collision if front >= obstacle_start
        return bike_front >= obstacle_start
    return would_collide

print("=" * 60)
print("Test 1: Moving RIGHT towards obstacle at x=100")
print("=" * 60)
# Bike currently at x=50, next step would be at x=55 (SPEED=5)
# Bike front is at back + 26, so:
#   - At x=50, front is at 76 (safe)
#   - At x=55, front is at 81 (safe)
#   - At x=74, front is at 100 (just touching - should this be safe or collision?)
#   - At x=75, front is at 101 (collision!)

collision_func = make_collision_func(obstacle_start=100, bike_front_offset=26)
result = binary_search_sim(start_safe=74, start_collide=75, would_collide_func=collision_func)

print("\n" + "=" * 60)
print("Test 2: What if collision boundary is at a fractional pixel?")
print("=" * 60)
# Due to mask pixels, the actual collision might be at pixel 100.0, but
# our bike front calculation might give us something like 99.7 or 100.3
# Let's test with a collision that happens at exactly 100.0

def would_collide_exact(bike_back_pos):
    bike_front = bike_back_pos + 26.0
    # Collision happens when front reaches exactly 100.0
    return bike_front >= 100.0

result = binary_search_sim(start_safe=73.5, start_collide=74.5, would_collide_func=would_collide_exact)

print("\n" + "=" * 60)
print("Test 3: What if mask collision detection has ±1 pixel uncertainty?")
print("=" * 60)
# In reality, mask collision might not be perfectly sharp
# It might report collision somewhere between 99 and 101

import random
random.seed(42)

def would_collide_fuzzy(bike_back_pos):
    bike_front = bike_back_pos + 26.0
    # Simulating mask uncertainty: collision boundary is fuzzy between 99.5 and 100.5
    boundary = 100.0 + (random.random() - 0.5) * 0.1  # ±0.05 pixel uncertainty
    return bike_front >= boundary

result = binary_search_sim(start_safe=73.5, start_collide=74.5, would_collide_func=would_collide_fuzzy)

print("\n" + "=" * 60)
print("Summary:")
print("=" * 60)
print("After 10 iterations of binary search, the gap between safe and collide")
print(f"is approximately {(1/2)**10:.6f} of the original gap (1.0 pixel).")
print(f"This is about {(1/2)**10 * 1000:.3f} millipielsxels.")
print("\nIf the final 'safe' position still collides, the backup loop will")
print("move backwards by 0.5 pixels per iteration, up to 10 pixels total.")
