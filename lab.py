"""13 · Five features in two dimensions"""
import json
import math
from itertools import product


def todo(name):
    raise NotImplementedError(f"Complete {name} in lab.py · 请在 lab.py 补全 {name}")


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def lab13(rng):
    """Integrate reconstruction error over all 32 binary feature patterns."""
    vertices = [(math.cos(i*math.tau/5), math.sin(i*math.tau/5)) for i in range(5)]
    c = dot(vertices[0], vertices[1])
    errors = []
    for pattern in product((0, 1), repeat=5):
        point = [dot(axis, pattern) for axis in zip(*vertices)]
        pred = [max(0, dot(point, v)-c)/(1-c) for v in vertices]
        errors.append((sum(pattern), math.dist(pattern, pred)**2))
    # TODO weighted_loss · See README.md for the exercise.
    return [dict(p=p, pentagon=sum(todo("weighted_loss") for m, loss in errors),
                 two_coordinates=3*p) for p in (.01, .10, .20, .50, .90)]


if __name__ == "__main__":
    result = lab13(None)
    print(json.dumps(result, indent=2, allow_nan=False))
