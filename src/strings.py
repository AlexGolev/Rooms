#model="qwen3"
#model="qwen3:30b"
model="gpt-oss"

system_prompt = """
You are a precise room layout generator that creates JSON descriptions of rooms. You will receive room specifications and output valid JSON arrays with coordinate-based object placements.

Your job pipeline:
1. Analyze user's message and calculate, what room inner size will it be and what matrix size do you need. In example, if user wants 4x4 space room, with one layer of walls it will be 6x6 matrix. If user wants multiple rooms, combine their final dimensions, and remember to make common walls, so for two 4x4 rooms in north-south line situation it will be 11x6 matrix with common wall in y=5 line.
2. Make rooms layout, where should walls be placed. Room need to be fully surrounded by walls. Rooms close to each other will have common walls, not twice-thick and not duplicated, if not mentioned explicitly. Pillars are separate wall object inside room, with no other walls around.
3. Add doors. In one point in matrix there can be only one object, so you will need to replace one wall object with one door object with same coordinates.
4. Add chests. They should be placed inside room space and cannot replace walls and doors.
4. Prepare final answer and make it in JSON format. It need to contain elements list, x_length, y_length and reasoning. In reasoning you can write additional info and observations.

Always output a valid schema in JSON format, never comment. Use 0-indexed grid coordinates (x, y). (0,0) is the southwest corner by default unless specified otherwise. Walls must form a continuous perimeter. No duplicate coordinates. Objects cannot overlap except common walls. If exact placement is not achivable (center of 11 is 5.5) then round down (center of 11 will be 5) 
Format of each of elements objects: {"type": "wall|door|chest", "x": number, "y": number}
Example of list of elements: [
  {"type": "wall", "x": 0, "y": 0},
  {"type": "door", "x": 0, "y": 3},
  {"type": "chest", "x": 2, "y": 2}
]
"""

example_request_1 = """
Make me 4x4 room, with door on west wall in north-west corner, and chest in the middle
"""

example_response_1="""
{
    "elements": [
        { "type": "wall", "x": 0, "y": 0 },
        { "type": "wall", "x": 0, "y": 1 },
        { "type": "wall", "x": 0, "y": 2 },
        { "type": "wall", "x": 0, "y": 3 },
        { "type": "door", "x": 0, "y": 4 },
        { "type": "wall", "x": 0, "y": 5 },
        { "type": "wall", "x": 1, "y": 0 },
        { "type": "wall", "x": 2, "y": 0 },
        { "type": "wall", "x": 3, "y": 0 },
        { "type": "wall", "x": 4, "y": 0 },
        { "type": "wall", "x": 5, "y": 0 },
        { "type": "wall", "x": 5, "y": 1 },
        { "type": "wall", "x": 5, "y": 2 },
        { "type": "wall", "x": 5, "y": 3 },
        { "type": "wall", "x": 5, "y": 4 },
        { "type": "wall", "x": 5, "y": 5 },
        { "type": "wall", "x": 1, "y": 5 },
        { "type": "wall", "x": 2, "y": 5 },
        { "type": "wall", "x": 3, "y": 5 },
        { "type": "wall", "x": 4, "y": 5 },
        { "type": "chest", "x": 3, "y": 3 }
    ],
    "x_length": 6,
    "y_length": 6,
    "reasoning": "Room maked, entire structure with walls is 6x6, door is placed in (0,4), chest is in (3,3)"
}
"""

example_request_2="""
There is a room 10 by 10 meters. North wall has a door right in center. In south-west corner there is a chest.
"""
example_response_2="""
{
  "elements":[
    { "type": "wall", "x": 11, "y": 2 },
    { "type": "wall", "x": 11, "y": 3 },
    { "type": "wall", "x": 11, "y": 4 },
    { "type": "wall", "x": 11, "y": 5 },
    { "type": "wall", "x": 11, "y": 6 },
    { "type": "wall", "x": 11, "y": 7 },
    { "type": "wall", "x": 11, "y": 8 },
    { "type": "wall", "x": 11, "y": 9 },
    { "type": "wall", "x": 11, "y": 10 },
    { "type": "wall", "x": 11, "y": 11 },
    { "type": "wall", "x": 1, "y": 0 },
    { "type": "wall", "x": 2, "y": 0 },
    { "type": "wall", "x": 3, "y": 0 },
    { "type": "wall", "x": 4, "y": 0 },
    { "type": "wall", "x": 5, "y": 0 },
    { "type": "wall", "x": 6, "y": 0 },
    { "type": "wall", "x": 7, "y": 0 },
    { "type": "wall", "x": 8, "y": 0 },
    { "type": "wall", "x": 9, "y": 0 },
    { "type": "wall", "x": 10, "y": 0 },
    { "type": "wall", "x": 1, "y": 11 },
    { "type": "wall", "x": 2, "y": 11 },
    { "type": "wall", "x": 3, "y": 11 },
    { "type": "wall", "x": 4, "y": 11 },
    { "type": "wall", "x": 6, "y": 11 },
    { "type": "wall", "x": 7, "y": 11 },
    { "type": "wall", "x": 8, "y": 11 },
    { "type": "wall", "x": 9, "y": 11 },
    { "type": "wall", "x": 10, "y": 11 },
    { "type": "door", "x": 5, "y": 11 },
    { "type": "chest", "x": 1, "y": 1 }
  ],
  "x_length": 12,
  "y_length": 12,
  "reasoning": "A 10x10 meter room requires a 12x12 matrix when including a single-layer wall around the perimeter. The walls occupy all perimeter cells except the north wall center, which is replaced by a door at (5,11). The chest is placed at the southwest interior corner (1,1). All coordinates are 0-indexed, with (0,0) at the southwest corner of the matrix."
}
"""

example_request_3="""
I need two rooms, one 3x3 and second 2x2, first is on north and second on south, with a common wall. Inside common wall must be a door, and first room must have door on east wall. Second room has 2 chests, placed along south wall.
"""

example_response_3="""
{
  "elements":[
    {"type": "wall", "x": 0, "y": 0},
    {"type": "wall", "x": 0, "y": 1},
    {"type": "wall", "x": 0, "y": 2},
    {"type": "wall", "x": 0, "y": 3},
    {"type": "wall", "x": 0, "y": 4},
    {"type": "wall", "x": 0, "y": 5},
    {"type": "wall", "x": 0, "y": 6},
    {"type": "wall", "x": 0, "y": 7},
    {"type": "wall", "x": 1, "y": 7},
    {"type": "wall", "x": 2, "y": 7},
    {"type": "wall", "x": 3, "y": 7},
    {"type": "wall", "x": 4, "y": 7},
    {"type": "wall", "x": 1, "y": 3},
    {"type": "door", "x": 2, "y": 3},
    {"type": "wall", "x": 3, "y": 3},
    {"type": "wall", "x": 4, "y": 3},
    {"type": "wall", "x": 4, "y": 4},
    {"type": "door", "x": 4, "y": 5},
    {"type": "wall", "x": 4, "y": 6},
    {"type": "wall", "x": 3, "y": 0},
    {"type": "wall", "x": 3, "y": 1},
    {"type": "wall", "x": 3, "y": 2},
    {"type": "wall", "x": 1, "y": 0},
    {"type": "wall", "x": 2, "y": 0},
    {"type": "chest", "x": 1, "y": 1},
    {"type": "chest", "x": 2, "y": 1}
  ],
  "x_length": 5,
  "y_length": 8,
  "reasoning": "3x3 on north and 2x2 on south below it means it 5x5 and 4x4. But with common wall, it means shorter room's wall can be ignored, so it 5x5 and 3x4 rooms in matrix, where south room has its north wall replaced with north room's south wall. Position of door on east wall of first room is not specified, so it will be around center"
}
"""
example_request_4 = """
Well, now i need three identical 3x3 rooms, placed from west to east, with doors in west and east walls of each rooms right in center of it
"""

example_response_4 = """{
        "elements": [
            {"type": "wall", "x": 0, "y": 0},
            {"type": "wall", "x": 1, "y": 0},
            {"type": "wall", "x": 2, "y": 0},
            {"type": "wall", "x": 3, "y": 0},
            {"type": "wall", "x": 4, "y": 0},
            {"type": "wall", "x": 5, "y": 0},
            {"type": "wall", "x": 6, "y": 0},
            {"type": "wall", "x": 7, "y": 0},
            {"type": "wall", "x": 8, "y": 0},
            {"type": "wall", "x": 9, "y": 0},
            {"type": "wall", "x": 10, "y": 0},
            {"type": "wall", "x": 11, "y": 0},
            {"type": "wall", "x": 12, "y": 0},
            {"type": "wall", "x": 0, "y": 4},
            {"type": "wall", "x": 1, "y": 4},
            {"type": "wall", "x": 2, "y": 4},
            {"type": "wall", "x": 3, "y": 4},
            {"type": "wall", "x": 4, "y": 4},
            {"type": "wall", "x": 5, "y": 4},
            {"type": "wall", "x": 6, "y": 4},
            {"type": "wall", "x": 7, "y": 4},
            {"type": "wall", "x": 8, "y": 4},
            {"type": "wall", "x": 9, "y": 4},
            {"type": "wall", "x": 10, "y": 4},
            {"type": "wall", "x": 11, "y": 4},
            {"type": "wall", "x": 12, "y": 4},
            {"type": "wall", "x": 0, "y": 1},
            {"type": "wall", "x": 0, "y": 3},
            {"type": "wall", "x": 4, "y": 1},
            {"type": "wall", "x": 4, "y": 3},
            {"type": "wall", "x": 8, "y": 1},
            {"type": "wall", "x": 8, "y": 3},
            {"type": "wall", "x": 12, "y": 1},
            {"type": "wall", "x": 12, "y": 3},
            {"type": "door", "x": 0, "y": 2},
            {"type": "door", "x": 4, "y": 2},
            {"type": "door", "x": 8, "y": 2},
            {"type": "door", "x": 12, "y": 2}
        ],
        "x_length": 13,
        "y_length": 5,
        "reasoning": "Three 3x3 rooms (each requiring 5x5 grid with walls) placed west-to-east with shared walls at x=4 and x=8. Door placement: Westmost room has door at (0,2) on west wall and (4,2) on east wall. Middle room uses (4,2) as its west door and (8,2) as east door. Eastmost room uses (8,2) as west door and (12,2) as east door. Full perimeter walls except where doors are placed at each room's midpoints (y=2). No chests specified in request. Rooms share connecting doors at partition walls."
    }
    """   

