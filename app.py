import os
from aiohttp import web
from wisp_server import WispServer

SECRET_PATH = "/wisp-ga7d6f0g1hb/"

async def health(request):
    return web.Response(text="OK")

def main():
    app = web.Application()
    wisp = WispServer()
    app.router.add_get("/", health)
    app.router.add_get(SECRET_PATH, wisp.handle_request)
    port = int(os.environ.get("PORT", 10000))
    web.run_app(app, host="0.0.0.0", port=port)

if __name__ == "__main__":
    main()