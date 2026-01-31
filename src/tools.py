from langchain.tools import tool

@tool
def get_line(x1, y1, x2, y2):
    """Get line from two points. Returns list of coordinates

    Args:
        x1: x coordinate of first point
        y1: y coordinate of first point
        x2: x coordinate of last point
        y2: y coordinate of last point
    """
    points = []
    steps = max(abs(x2 - x1), abs(y2 - y1))
    
    if steps == 0:
        return [(x1, y1)]
    
    for i in range(steps + 1):
        t = i / steps
        x = round(x1 + (x2 - x1) * t)
        y = round(y1 + (y2 - y1) * t)
        points.append((x, y))
    
    return list(set(points))