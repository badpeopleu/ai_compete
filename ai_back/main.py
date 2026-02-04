import asyncio
from fastapi import FastAPI
from ollama import AsyncClient, Client
from starlette.responses import StreamingResponse
import time
import json
from fastapi.middleware.cors import CORSMiddleware
from mysql_util.connect import mysql_connect
from tools import add



app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

client = AsyncClient(
    host='http://10.0.53.2:11434',   #远程服务器上ollama地址
    headers={'x-some-header': 'some-value'}
    )


@app.get("/ai/")
async def index(question: str, username: str):
    return {"answer": f"你问的问题是: {question}"}

async def generate_data(username, question):
    my_con = mysql_connect()
    history = my_con.get_messeages(username)
    history.extend([
        {"role": "system", "content": "你是一个助手，应该用中文回答用户问题"},
        {"role": username, "content": question}])
    print("历史消息:", history)
    if not history:
        history = [
            {"role": username, "content": question}]
        my_con.insert_message(username, question)
    my_con.insert_message(username, question)
    my_con.db.close()
    chat = client.chat(
        model="qwen3:4b",
        messages=history,
        stream=True,
        think=True,
        tools=[add]
    )
    is_thinking = False
    available_functions = {
        "将两个数相加": add
    }
    print("AI回答:")
    async for chunk in await chat:
        if chunk.message.thinking and not is_thinking:
            is_thinking = True
            yield "思考中...\n"
        if chunk.message.thinking:
            print(chunk.message.thinking, end="", flush=True)
            yield chunk.message.thinking
        elif chunk.message.tool_calls:
            function_to_call = available_functions.get(chunk.message.tool_name)
            if function_to_call == add:
                res = function_to_call
                print(res)
        elif chunk.message.content:
            if is_thinking:
                is_thinking = False
                print("回答问题")
            print(chunk["message"]["content"], end="", flush=True)
            yield chunk["message"]["content"]

@app.get("/stream/")
async def stream(question: str, username: str):
    return StreamingResponse(generate_data(username, question), media_type="application/json")
