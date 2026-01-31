from typing import TypedDict, List, Optional
from langgraph.graph import StateGraph, START, END
from src.nodes import render, llm
from src.models import RoomState
import requests
from src.strings import model

# from dotenv import load_dotenv

# load_dotenv()
    # os.environ["OPENAI_API_KEY"] = getpass.getpass("Enter your OpenAI API key: ")

# print(f"Downloading model: {model}")
# response = requests.post("http://ollama:11434/api/pull", f'{{"name": "{model}"}}')
# print(f"Status Code: {response.status_code}")
# print(f"Response: {response.text}")

# Создание графа с улучшенным анализом
graph_builder = StateGraph(RoomState)

#graph_builder.add_node("analyze", llm.chat_ollama)
#graph_builder.add_node("analyze", llm.test_output)
graph_builder.add_node("analyze", llm.chat_openai)

graph_builder.add_node("generate", render.generate_layout)
graph_builder.add_node("render", render.render_visualization)

graph_builder.add_edge(START, "analyze")
graph_builder.add_edge("analyze", "generate")
graph_builder.add_edge("generate", "render")
graph_builder.add_edge("render", END)

graph = graph_builder.compile()

# Тестирование
initial_state: RoomState = {
    #"description": "Make 3 rooms, two 3x3 in horisontal line and third 7x9 below them. Connect them with doors, and biggest one must have additional door to outside. Place 2 chest inside each room",
    "description": 'Make me 4x4 room, with door on west wall in north-west corner, and chest in the middle',
    "parsed_elements": [],
    "layout": [],
    "visualization": "",
    "dimensions": {}
}

result = graph.invoke(initial_state)
print("\n" + result["visualization"])