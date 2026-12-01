# Offline check (2026-11-30): print the JSON events our code would send Nova, built by the real builders. No AWS.
# Run with the web project's venv (which has careonex_voice): uv run --frozen python nova_events.py
import base64, json, os
os.environ.setdefault("CAREONEX_KNOWLEDGE_MODE", "rag")
from careonex_voice.providers.nova_sonic import events
from careonex_voice.knowledge.modes import call_setup_from_env
setup = call_setup_from_env()
print("mode:", setup.mode.value, "| tools:", [t["toolSpec"]["name"] for t in setup.tools], "| prompt chars:", len(setup.system_prompt))
print("sessionStart:", events.session_start())
ps = json.loads(events.prompt_start("<prompt-uuid>", setup.tools))
ps["event"]["promptStart"]["toolConfiguration"]["tools"] = [f"<toolSpec {t['toolSpec']['name']}>" for t in setup.tools]
print("promptStart:", json.dumps(ps))
print("contentStart(SYSTEM):", events.text_content_start("<prompt-uuid>", "<system-uuid>", "SYSTEM"))
print("contentStart(AUDIO USER):", events.audio_content_start("<prompt-uuid>", "<audio-uuid>"))
frame = bytes(1024)
ev = events.audio_input("<prompt-uuid>", "<audio-uuid>", base64.b64encode(frame).decode())
b64len = len(base64.b64encode(frame))
real = events.audio_input("0"*36, "0"*36, base64.b64encode(frame).decode())
print(f"audioInput: 1,024 PCM bytes -> {b64len} base64 chars -> one event of {len(real.encode())} bytes (with real 36-char UUIDs)")
print("toolResult trio:", [json.loads(e)["event"].popitem()[0] for e in events.tool_result_events("p","c","t","{}")])
print("close:", events.content_end("<prompt-uuid>","<audio-uuid>"), events.prompt_end("<prompt-uuid>"), events.session_end())
