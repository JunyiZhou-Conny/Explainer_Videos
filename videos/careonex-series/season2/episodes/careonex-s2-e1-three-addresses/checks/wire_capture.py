# Offline check (2026-11-30): prints the exact HTTP bytes the voice tool sends to retrieve.
# Run from a copy of src/web (uv sync --frozen): uv run --frozen python wire_capture.py [key]
# No AWS: a local socket listener on 127.0.0.1:18080 plays retrieve.
import socket, threading, os, sys
srv = socket.socket(); srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1); srv.bind(("127.0.0.1", 18080)); srv.listen(1)
def serve():
    c,_ = srv.accept(); data=b""
    while b"\r\n\r\n" not in data: data += c.recv(4096)
    head, body = data.split(b"\r\n\r\n",1)
    n = int([l for l in head.split(b"\r\n") if l.lower().startswith(b"content-length")][0].split(b":")[1])
    while len(body) < n: body += c.recv(4096)
    print((head+b"\r\n\r\n"+body).decode().replace("\r\n","\n"))
    c.sendall(b'HTTP/1.1 200 OK\r\ncontent-type: application/json\r\ncontent-length: 15\r\n\r\n{"passages":[]}'); c.close()
t=threading.Thread(target=serve); t.start()
os.environ["CAREONEX_RETRIEVE_URL"]="http://127.0.0.1:18080"
if len(sys.argv)>1: os.environ["CAREONEX_RETRIEVE_API_KEY"]="<API_KEY>"
from careonex_voice.knowledge import retrieval
print(retrieval.lookup_program_info_sync({"query":"What is the income limit for MLTSS in New Jersey?"}).keys())
t.join()
