# Offline check (2026-11-30): one mock-mode call over /ws/voice, logging every message both ways.
# Needs the bridge (CAREONEX_MOCK=1, provider fake) on 127.0.0.1:8765 and a mock retrieve behind it. No AWS.
# Run with the web project's venv: uv run --frozen python ws_mock_call.py [origin]
import asyncio, json, sys, time
import websockets

ORIGIN = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8765"
FRAME = bytes(1024)  # one worklet frame: 512 silent PCM16 samples = 32 ms at 16 kHz

async def main():
    t0 = time.monotonic()
    stamp = lambda: f"{time.monotonic() - t0:6.3f}s"
    sent = 0
    async with websockets.connect("ws://127.0.0.1:8765/ws/voice", origin=ORIGIN, max_size=None) as ws:
        print(stamp(), "<- handshake ok (101)")
        ready = False
        async def pump():
            nonlocal sent
            while True:
                if ready:
                    await ws.send(FRAME); sent += 1
                await asyncio.sleep(0.032)
        pumper = asyncio.create_task(pump())
        binary = 0
        try:
            while time.monotonic() - t0 < 4.0:
                try:
                    msg = await asyncio.wait_for(ws.recv(), timeout=0.2)
                except asyncio.TimeoutError:
                    continue
                if isinstance(msg, bytes):
                    binary += 1
                    print(stamp(), f"<- binary {len(msg)} bytes (audio #{binary})")
                else:
                    m = json.loads(msg)
                    if m.get("type") == "tool" and m.get("result"):
                        r = m["result"]; m["result"] = {"passages": f"[{len(r.get('passages') or [])} passages]", "keys": sorted(r)}
                    print(stamp(), "<-", json.dumps(m, ensure_ascii=False)[:400])
                    if m.get("type") == "ready":
                        ready = True; print(stamp(), "-> start streaming 1,024-byte frames every 32 ms")
        finally:
            pumper.cancel()
        print(stamp(), f"-> {sent} binary frames sent ({sent*1024} bytes)")
        await ws.send(json.dumps({"type": "stop"})); print(stamp(), '-> {"type":"stop"}')

asyncio.run(main())
