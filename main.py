from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, FileResponse
from fastapi.staticfiles import StaticFiles
from sse_starlette.sse import EventSourceResponse
from openai import OpenAI
from pydantic import BaseModel
import json

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")

client = OpenAI(base_url="http://localhost:1234/v1", api_key="lm-studio")


class TranslateRequest(BaseModel):
    source_lang: str
    target_lang: str
    text: str


@app.get("/", response_class=HTMLResponse)
async def index():
    return FileResponse("static/index.html")


@app.post("/translate")
async def translate(req: TranslateRequest):
    async def event_generator():
        stream = client.chat.completions.create(
            model="mradermacher/translategemma-4b-it",
            messages=[
                {
                    "role": "user",
                    "content": f"{req.source_lang} to {req.target_lang}: {req.text}",
                }
            ],
            stream=True,
        )
        for chunk in stream:
            if chunk.choices and chunk.choices[0].delta.content:
                yield {
                    "event": "token",
                    "data": json.dumps(
                        {"content": chunk.choices[0].delta.content}, ensure_ascii=False
                    ),
                }
        yield {"event": "done", "data": "{}"}

    return EventSourceResponse(event_generator())


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8002)
