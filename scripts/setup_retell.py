"""Pushes system-prompt.md to Retell and sets up the agents.

Run from the project folder: python3 scripts/setup_retell.py
Only sends HTTPS requests to Retell. Safe to run again, it updates what exists.
"""
import json
import sys

from retell_api import call

IDS_FILE = "retell-ids.json"

# used when a call does not send its own values
DEFAULTS = {
    "company_name": "Aangan Capital",
    "customer_name": "Rohan Mehta",
    "agent_name": "Riya",
    "agent_gender": "female",
    "language_to_speak": "English",
    "additional_context_from_rag": "NONE",
}

# the closing line is spoken by the agent itself, so the tool stays silent
END_CALL = {
    "type": "end_call",
    "name": "end_call",
    "description": "Hang up. Use only after you have said the closing sentence.",
    "speak_during_execution": False,
}

# same settings for both languages, only language and name differ
COMMON = {
    "voice_id": "inworld-Saanvi",
    "timezone": "Asia/Kolkata",
    "data_storage_setting": "everything",
    "interruption_sensitivity": 0.8,
    "max_call_duration_ms": 600000,
    "voicemail_option": {"action": {"type": "hangup"}},
    "handbook_config": {},
    "contact_memory_config": {"enable_read": False, "enable_update": False},
    "reminder_max_count": 2,
    "end_call_after_silence_ms": 90000,
    "boosted_keywords": ["Aangan", "{{customer_name}}", "lakh", "crore", "EMI", "salaried", "self-employed", "agricultural"],
}


def check(name, result):
    if "http_error" in result:
        sys.exit(f"{name} failed: {result}")
    print(name, "ok")
    return result


prompt = open("system-prompt.md", encoding="utf-8").read()
# the English LLM and agent were first made in the dashboard, their ids are in this file
ids = json.load(open(IDS_FILE))


def llm_settings(language):
    return {
        "model": "tell-1",
        "general_prompt": prompt,
        "general_tools": [END_CALL],
        "start_speaker": "agent",
        "begin_message": None,
        "default_dynamic_variables": {**DEFAULTS, "language_to_speak": language},
    }


check("update english llm", call("PATCH", f"/update-retell-llm/{ids['llm']}", llm_settings("English")))

# the Hindi agent has its own LLM only so that its default language is Hindi
if "hindi_llm" in ids:
    check("update hindi llm", call("PATCH", f"/update-retell-llm/{ids['hindi_llm']}", llm_settings("Hindi")))
else:
    ids["hindi_llm"] = check("create hindi llm", call("POST", "/create-retell-llm", llm_settings("Hindi")))["llm_id"]

check("update english agent", call("PATCH", f"/update-agent/{ids['english_agent']}", {
    "agent_name": "Aangan LAP - English",
    "language": "en-IN",
    **COMMON,
}))

hindi = {
    "agent_name": "Aangan LAP - Hindi",
    "language": "hi-IN",
    "response_engine": {"type": "retell-llm", "llm_id": ids["hindi_llm"]},
    **COMMON,
}
if "hindi_agent" in ids:
    check("update hindi agent", call("PATCH", f"/update-agent/{ids['hindi_agent']}", hindi))
else:
    ids["hindi_agent"] = check("create hindi agent", call("POST", "/create-agent", hindi))["agent_id"]

if "chat_agent" not in ids:
    res = check("create chat agent", call("POST", "/create-chat-agent", {
        "response_engine": {"type": "retell-llm", "llm_id": ids["llm"]},
        "agent_name": "Aangan LAP - text tests"}))
    ids["chat_agent"] = res["agent_id"]

json.dump(ids, open(IDS_FILE, "w"), indent=1)
print(ids)
