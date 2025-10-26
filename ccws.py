from pathlib import Path
from falcon.asgi import App, Request, Response, WebSocket
from hypercorn.asyncio import serve
from hypercorn.config import Config
import asyncio as aio


INDEX_PATH = Path("index.html")
queue: aio.Queue[bytes] = aio.Queue(16)

class InputResource:
    async def on_get(self, req: Request, resp: Response):
        resp.content_type = "text/html"
        resp.text = INDEX_PATH.read_text()

    async def _handle_receiving(self, ws: WebSocket, proc: aio.subprocess.Process):
        while True:
            data = await ws.receive_data()
            proc.stdin.write(data)
            print("recv/write", len(data))

    async def _handle_enqueuing(self, proc: aio.subprocess.Process):
        while True:
            data = await proc.stdout.readexactly(512)
            await queue.put(data)
            print("read/put", len(data))

    async def on_websocket(self, req: Request, ws: WebSocket):
        await ws.accept()
        print("hi in!")
        proc = await aio.create_subprocess_exec("ffmpeg", "-i", "pipe:0", "-ac", "1", "-ar", "48k", "-acodec", "dfpwm", "-f", "dfpwm", "pipe:1", stdin=aio.subprocess.PIPE, stdout=aio.subprocess.PIPE, stderr=aio.subprocess.PIPE)
        await aio.gather(self._handle_receiving(ws, proc), self._handle_enqueuing(proc))

class OutputResource:
    async def on_websocket(self, req: Request, ws: WebSocket):
        await ws.accept()
        print("hi out!")
        while True:
            chunk = await queue.get()
            await ws.send_data(chunk)
            print("get/send", len(chunk))

app = App()
app.add_route("/in", InputResource())
app.add_route("/out", OutputResource())

aio.run(serve(app, Config()))
