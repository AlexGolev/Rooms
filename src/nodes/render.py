from src.models import RoomState

def generate_layout(state: RoomState):
    """Преобразование объектов в схему сетки"""
    
    width = state['dimensions']['x']
    depth = state['dimensions']['y']
    
    grid = [['.' for _ in range(width)] for _ in range(depth)]

    for elem in state['parsed_elements']:
        x, y = elem['x'], elem['y']
        if 0 <= x < width and 0 <= y < depth:
            if elem['type'] == 'wall':
                grid[y][x] = '#'
            elif elem['type'] == 'door':
                grid[y][x] = 'D'
            elif elem['type'] == 'chest':
                grid[y][x] = 'C'
    
    state['layout'] = grid
    print(f"Создана сетка: {width}x{depth}")
    return state

def render_visualization(state: RoomState):
    """Преобразование сетки в ASCII-строку."""
    grid = state['layout']
    viz_lines = []
    for row in grid:
        viz_lines.append(' '.join(row))
    viz_lines.reverse()
    state['visualization'] = '\n'.join(viz_lines)
    return state