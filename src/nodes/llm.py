from langchain_ollama import ChatOllama
from langchain_openai import ChatOpenAI
from src.models import RoomAnalysis, RoomState
from src.strings import system_prompt, model, example_request_1, example_response_1, example_request_2, example_response_2, example_request_3, example_response_3, example_request_4, example_response_4
from langchain.messages import AIMessage, SystemMessage, HumanMessage
import os
from dotenv import load_dotenv

def chat_ollama(state: RoomState):
    """Генерация ответа и парсинг"""
    print("Time to generate")

    llm = ChatOllama(
        base_url="http://ollama:11434",
        model=model,
        temperature=0.9,
        reasoning=True,
        format="json",
        output_schema=RoomAnalysis
    )
    messages = [
        SystemMessage(system_prompt),
        HumanMessage(example_request_1),
        AIMessage(example_response_1),
        HumanMessage(example_request_2),
        AIMessage(example_response_2),
        HumanMessage(example_request_3),
        AIMessage(example_response_3),
        HumanMessage(state['description']),
    ]
    stream = llm.stream(messages)

    collected_content = []

    for chunk in stream:
        if hasattr(chunk, 'content') and chunk.content:
            collected_content.append(chunk.content)

        if hasattr(chunk, 'additional_kwargs') and 'reasoning_content' in chunk.additional_kwargs:
            reasoning = chunk.additional_kwargs['reasoning_content']
            if reasoning: 
                print(reasoning, end="", flush=True)
    
    full_content = "".join(collected_content)
    print("\n" + full_content)
    resp = RoomAnalysis.model_validate_json(full_content)

    print(resp.reasoning)

    elements_dict = []
    for elem in resp.elements:
        elements_dict.append({
            "type": elem.type,
            "x": elem.x,
            "y": elem.y
        })
    
    state['parsed_elements'] = elements_dict
    state['dimensions'] = {"x": resp.x_length, "y": resp.y_length}

    return state

def test_output(state: RoomState):
    content = example_response_3

    resp = RoomAnalysis.model_validate_json(content)

    print(resp.reasoning)

    elements_dict = []
    for elem in resp.elements:
        elements_dict.append({
            "type": elem.type,
            "x": elem.x,
            "y": elem.y
        })
    
    state['parsed_elements'] = elements_dict
    state['dimensions'] = {"x": resp.x_length, "y": resp.y_length}

    return state

def chat_openai(state: RoomState):
    """Генерация ответа и парсинг"""
    print("Time to generate")

    load_dotenv()
    llm = ChatOpenAI(
        base_url="https://openrouter.ai/api/v1",
        model="tngtech/deepseek-r1t2-chimera:free",
        stream_usage=True,
    ).bind_tools(
        [],
        response_format=RoomAnalysis,
        strict=True
    )
    messages = [
        SystemMessage(system_prompt),
        HumanMessage(example_request_1),
        AIMessage(example_response_1),
        HumanMessage(example_request_2),
        AIMessage(example_response_2),
        HumanMessage(example_request_3),
        AIMessage(example_response_3),
        HumanMessage(example_request_4),
        AIMessage(example_response_4),
        HumanMessage(state['description']),
    ]
    stream = llm.stream(messages)

    collected_content = []

    for chunk in stream:
        if hasattr(chunk, 'content') and chunk.content:
            collected_content.append(chunk.content)
            print(chunk.content, end="", flush=True)
    
    full_content = "".join(collected_content)
    resp = RoomAnalysis.model_validate_json(full_content)

    elements_dict = []
    for elem in resp.elements:
        elements_dict.append({
            "type": elem.type,
            "x": elem.x,
            "y": elem.y
        })
    
    state['parsed_elements'] = elements_dict
    state['dimensions'] = {"x": resp.x_length, "y": resp.y_length}

    return state