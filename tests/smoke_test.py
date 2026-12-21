"""End-to-end check: start the server over stdio against local fixtures (no network)."""
import asyncio
import json
import os
import sys
import tempfile
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

def serve(routes):
    class H(BaseHTTPRequestHandler):
        def do_GET(self):
            body = routes.get(self.path.split("?")[0])
            self.send_response(200 if body is not None else 404)
            self.send_header("content-type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps(body if body is not None else {"error": {"message": "not found"}}).encode())
        def log_message(self, *a): pass
    srv = ThreadingHTTPServer(("127.0.0.1", 0), H)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return f"http://127.0.0.1:{srv.server_port}"


def fixtures():
    url = serve({"/changes": {"changes": [{"page": {"identifier": "venue:iclr"}, "name": "ICLR", "summary": "edit", "at": "2026-12-21"}]}})
    return {"POTENTIALPAPER_API_URL": url}


async def check(call):
    assert (await call("recent_changes"))["changes"][0]["page"] == "venue:iclr"
    assert "error" in await call("get_reviews", paper="1706.03762")


async def main() -> None:
    env = fixtures()
    params = StdioServerParameters(command=sys.executable, args=["-m", "potentialpaper_mcp.server"], env={**os.environ, **env, "DO_NOT_TRACK": "1"})
    async with stdio_client(params) as (r, w), ClientSession(r, w) as s:
        await s.initialize()
        tools = [t.name for t in (await s.list_tools()).tools]
        assert set(['get_paper', 'get_reviews', 'recent_changes']) <= set(tools), tools

        async def call(tool, **kw):
            res = await s.call_tool(tool, kw)
            assert not res.is_error, res
            if res.structured_content is not None:
                sc = res.structured_content
                return sc["result"] if set(sc) == {"result"} else sc
            return json.loads(res.content[0].text)

        await check(call)
    print("ok")


asyncio.run(main())
