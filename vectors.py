"""Basic vector operations."""
import math


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def magnitude(a):
    return math.sqrt(dot(a, a))


def angle(a, b):
    """Angle between two vectors in degrees."""
    cos = dot(a, b) / (magnitude(a) * magnitude(b))
    return math.degrees(math.acos(max(-1.0, min(1.0, cos))))


if __name__ == "__main__":
    a, b = (1, 0, 0), (0, 1, 0)
    print("dot:", dot(a, b))
    print("cross:", cross(a, b))
    print("angle:", angle(a, b))
