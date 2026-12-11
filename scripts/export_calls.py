"""Saves the recording and transcript of every finished call into evidence/calls/.

Run from the project folder: python3 scripts/export_calls.py
"""
import hashlib
import json
import os
import urllib.request
from datetime import datetime, timedelta, timezone

from retell_api import call

OUT = "evidence/calls"
IST = timezone(timedelta(hours=5, minutes=30))
IDS = json.load(open("retell-ids.json"))


def prompt_version(c):
    llm_id = IDS["hindi_llm"] if c["agent_id"] == IDS["hindi_agent"] else IDS["llm"]
    llm = call("GET", f"/get-retell-llm/{llm_id}")
    # the hash is only trustworthy if the prompt was not edited after the call
    if llm["last_modification_timestamp"] > c["start_timestamp"]:
        return "unknown, prompt was edited after this call"
    return hashlib.sha256(llm["general_prompt"].encode()).hexdigest()[:12]


def transcript_lines(c):
    lines = []
    for turn in c.get("transcript_with_tool_calls", []):
        if turn["role"] == "agent":
            lines.append("Agent: " + turn["content"])
        elif turn["role"] == "user":
            lines.append("Customer: " + turn["content"])
        elif turn["role"] == "tool_call_invocation":
            lines.append("[tool: " + turn["name"] + "]")
    return lines


def export(call_id):
    c = call("GET", f"/v2/get-call/{call_id}")
    start = datetime.fromtimestamp(c["start_timestamp"] / 1000, IST)
    language = "hindi" if c["agent_id"] == IDS["hindi_agent"] else "english"
    name = f"{start:%m%d-%H%M}_{language}_{call_id[-6:]}"
    cost = c.get("call_cost", {}).get("combined_cost", 0) / 100

    header = [
        f"Call ID: {call_id}",
        f"Agent: {c.get('agent_name')}",
        f"Started: {start:%d %b %Y %H:%M} IST",
        f"Duration: {c.get('duration_ms', 0) // 1000} seconds",
        f"Ended by: {c.get('disconnection_reason')}",
        f"Prompt version: {prompt_version(c)}",
        f"Cost: ${cost:.2f}",
        f"Recording: {c.get('recording_url')}",
        f"Call log: {c.get('public_log_url')}",
    ]
    with open(f"{OUT}/{name}.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(header + [""] + transcript_lines(c)) + "\n")

    if c.get("recording_url"):
        urllib.request.urlretrieve(c["recording_url"], f"{OUT}/{name}.wav")
    print(name, header[3], header[4], header[6])


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for item in call("POST", "/v3/list-calls", {"limit": 100})["items"]:
        if item["call_status"] == "ended":
            export(item["call_id"])
