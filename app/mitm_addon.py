import json
from pathlib import Path

from mitmproxy import ctx, http


HOST = "courier.wb.ru"
PATH = "/mobile-api/delivery-api-proxy/api/v2/delivery/find-free-tasks-by-coords"
AUTH_FILE = Path(__file__).parent.parent / "data" / "auth.json"

_last = None


def request(flow: http.HTTPFlow) -> None:
    global _last

    req = flow.request
    if req.pretty_host != HOST or not req.path.startswith(PATH):
        return  

    data = {
        "url": req.pretty_url,
        "headers": {k: v for k, v in req.headers.items()},
    }
    if data == _last:
        return

    AUTH_FILE.parent.mkdir(exist_ok=True)
    tmp = AUTH_FILE.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, indent=4, ensure_ascii=False), encoding="utf-8")
    tmp.replace(AUTH_FILE)

    _last = data
    ctx.log.info("Данные запроса обновлены в auth.json")
