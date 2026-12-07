"""Cloudflare Python Worker: GET /jobs?city=Pune&q=analyst[&fresher_only=false]."""
import json
from urllib.parse import parse_qs, urlparse

from jobfeed.feed import search
from jobs_data import JOBS


def handle(url):
    parsed = urlparse(url)
    if parsed.path.rstrip("/") != "/jobs":
        return 404, {"error": "not found"}
    qs = parse_qs(parsed.query)
    one = lambda k: qs[k][0] if k in qs else None
    fresher_only = (one("fresher_only") or "true").lower() != "false"
    return 200, search(JOBS, one("city"), one("q"), fresher_only)


try:
    from workers import Response, WorkerEntrypoint

    class Default(WorkerEntrypoint):
        async def fetch(self, request):
            status, body = handle(request.url)
            return Response(json.dumps(body), status=status, headers={"content-type": "application/json"})
except ImportError:  # running outside the Workers runtime (tests)
    pass
