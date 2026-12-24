import math

def dist(a, b):
    return math.hypot(a[0] - b[0], a[1] - b[1])

def cross(o, a, b):
    return (a[0]-o[0])*(b[1]-o[1]) - (a[1]-o[1])*(b[0]-o[0])

n = int(input().strip())
points = [tuple(map(int, input().split())) for _ in range(n)]

points.sort()


left_x = points[0][0]
right_x = points[-1][0]
left_candidates = [p for p in points if p[0] == left_x]
right_candidates = [p for p in points if p[0] == right_x]


left_wall_top = max(left_candidates, key=lambda p: p[1])
right_wall_top = max(right_candidates, key=lambda p: p[1])


lower = []
for p in points:
    while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
        lower.pop()
    lower.append(p)


lower = [p for p in lower if left_x <= p[0] <= right_x]


bowl_points = [left_wall_top] + sorted(lower, key=lambda p: (p[0], p[1])) + [right_wall_top]


final_path = []
for p in bowl_points:
    if not final_path or p != final_path[-1]:
        final_path.append(p)

perimeter = 0.0

for i in range(len(final_path) - 1):
    perimeter += dist(final_path[i], final_path[i+1])

print(int(perimeter + 0.5), end="")
