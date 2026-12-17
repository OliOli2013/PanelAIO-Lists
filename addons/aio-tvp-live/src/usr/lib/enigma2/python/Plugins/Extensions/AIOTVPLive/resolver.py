"""Request the current HLS address from TVP VOD on the receiver."""
import json
import re
from http.server import BaseHTTPRequestHandler, HTTPServer
from socketserver import ThreadingMixIn
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import Request, urlopen

from .channels import CHANNEL_IDS

PORT = 17989
PATH = re.compile(r"/tvp/([0-9]+)/index\.m3u8\Z")
API = "https://vod.tvp.pl/api/products/{}/videos/playlist?platform=BROWSER&videoType=LIVE&lang=pl"


def current_stream(channel):
    request = Request(API.format(channel), headers={
        "Accept": "application/json",
        "Cache-Control": "no-cache",
        "User-Agent": "AIO-Team-TVPLive/1.0",
    })
    with urlopen(request, timeout=8) as response:
        body = json.loads(response.read(128 * 1024).decode("utf-8"))
    if body.get("code") or body.get("drm"):
        return None
    for source in body.get("sources", {}).get("HLS", []):
        address = source.get("src", "")
        parsed = urlsplit(address)
        if parsed.scheme == "https" and parsed.hostname and not any(ord(c) < 32 for c in address):
            return address
    return None


class TVPHandler(BaseHTTPRequestHandler):
    server_version = "AIO-TVPLive/1.0"

    def answer(self):
        match = PATH.fullmatch(self.path)
        if not match or match.group(1) not in CHANNEL_IDS:
            self.send_error(404)
            return
        try:
            address = current_stream(match.group(1))
        except HTTPError as error:
            code = error.code if error.code in (401, 403, 404, 429, 451) else 502
            self.send_error(code)
            return
        except (URLError, OSError, ValueError, TypeError, AttributeError):
            self.send_error(502)
            return
        if not address:
            self.send_error(503, "TVP HLS unavailable")
            return
        self.send_response(302)
        self.send_header("Location", address)
        self.send_header("Cache-Control", "no-store, max-age=0")
        self.send_header("Content-Length", "0")
        self.end_headers()

    do_GET = answer
    do_HEAD = answer

    def log_message(self, message, *args):
        pass


class TVPServer(ThreadingMixIn, HTTPServer):
    daemon_threads = True
    allow_reuse_address = True

    def get_request(self):
        conn, peer = super().get_request()
        conn.settimeout(12)
        return conn, peer
