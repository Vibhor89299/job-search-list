"""GET /jobs?city=Pune&q=analyst[&fresher_only=false] -> JSON list, newest first."""
from flask import Flask, jsonify, request

from jobfeed.feed import load, search

app = Flask(__name__)
JOBS = load()


@app.get("/jobs")
def jobs():
    fresher_only = request.args.get("fresher_only", "true").lower() != "false"
    return jsonify(search(JOBS, request.args.get("city"), request.args.get("q"), fresher_only))
