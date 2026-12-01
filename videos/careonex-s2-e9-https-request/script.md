# CareOneX S2 E9 · To the cloud II: one URL said 200, then 401, then "reranked in 367 ms". Who said no? — script & visual plan (v1)

Series: *CareOneX, season 2* (`videos/careonex-series/SEASON2.md`, section "E9"). Watch after E1, E5 and E8.
Next: E10 (the log lines this box printed, and what it cost). Plan and every fact: `BRIEF.md` (this folder; binding,
including its conflict table, "Things never to do" and the privacy rules). Evidence per on-screen fact: `SOURCES.md`.

Audience: Conny first (knows RAG deeply; new to infra; specified the key check and the keyless `/health` in her own
plan, `87fd0ac`, but never ran the AWS deployment herself), then any teammate who knows Python and RAG. Goal: after
E9 she can trace one request hop by hop (phone book → door list A → door 443 → seal → receptionist → clipboard →
door list B → door 8080 → key reader → Bedrock + reranker → back), tell the desk's HTML 503 from our JSON 503,
explain the default VPC (region, buildings, streets, network card, two door lists, public-address coins), put the
three hats on a timeline, follow the key from `openssl rand` to `compare_digest` (and its two names), explain why
`/health` stays keyless and cheap, do the latency budget, and list what M5 must fix before recreating the service.

**Narrated.** SAY lines are spoken (Kokoro `af_heart`, 0.95×, quiet music bed) and shown as subtitles (Chinese
above, English below). Repo facts at CareOneX `milestone4` @ `b75a300` (2026-11-28). MEASURED = offline re-enactments
on 2026-11-30 (mock mode, practice key `practice-not-real`, `checks/key_gate.py`, `docker compose config`, the step-4
`sed` in an empty shell, arithmetic), no AWS. **The service was deleted on 11-26**: every cloud frame is a schematic
`illustration`; never a console screenshot.

Source tags: READ IN CODE · TEAM NOTES · MEASURED · INFERRED (PURPLE, filled, with the settling command on screen).
Colours (BRIEF "Colours"): the account = ORANGE dashed building, the default VPC a thinner ORANGE dashed wall, subnets
pale ORANGE street strips · AWS managed pieces (phone book desks, ALB, Secrets Manager, ECR, Bedrock, STS, S3,
CloudWatch Logs) ORANGE, tag AWS · our task = BLUE box in a dashed ORANGE microVM outline, RED stamp "deleted 11-26"
at rest · the reranker lighter BLUE LIBRARY nested in the task · laptop / terminal GREY, `web` BLUE inside it · hops,
ports (numbered doors: 443 on the ALB, 8080 on the task, 80 dotted "?"), URLs PINK · the request = YELLOW token on a
PINK arrow, responses with a status badge (200 WHITE, 401 / 503 RED) · TLS = WHITE padlock that breaks in two at the
ALB · hats, the secret's locker padlock, a person's badge WHITE · the key value never drawn: WHITE key glyph `••••` ·
money GOLD (coins, meter) · 401, HTML 503, stale lines, the empty `valueFrom` RED · INFERRED PURPLE. Never TEAL.

Conventions (as in S2 E1 / E8):
- Every spoken sentence starts with a capital letter or a digit (sentence split = TTS gaps, subtitle cues and the
  Chinese alignment). No backticks, symbols or parentheses in SAY.
- Spoken forms: ports in words ("four forty-three", "eighty eighty", "port eighty"); status codes in words ("two
  hundred", "four oh one", "four twenty-two", "five oh three"); paths as words ("slash health", "slash retrieve");
  "vee CPU"; "S T S"; "A C two fifteen"; "the x API key header"; "CareOneX API key" and "CareOneX retrieve API key"
  for the two variable names; "just U I cloud". Times of day in words, always UTC. Hashes, ARNs, addresses and the
  key are never read aloud; the screen keeps the exact spelling.
- Privacy (BRIEF): never on screen or in SAY — the account id (`<TEAM_ACCOUNT_ID>`), the service hostname
  (`<SERVICE_URL>`; the generic `<name>.ecs.us-east-1.on.aws` is fine), real ARNs, any key value (re-enactments
  show `practice-not-real`), public IPs (private ones only as `172.31.x.x`), security-group / ENI ids, log-stream
  names, `get-secret-value` in any terminal. `docker-compose.cloud.yml:4-5`'s comment only as quoted text in a
  `code_panel()`, never run.
- Authorship: "the plan you wrote asked for it; the objective-5 commit built it"; never claim who typed the deploy
  commands; the deploy commits sit on a WHITE dashed "Claude" lane.
- `PONDER(n s, "question")`: after that SAY block, `pause_and_ponder(self, "question", seconds=n)` (silent YELLOW
  timer); the card is removed at the start of the next block, whose SAY gives the answer. Five in the video.
- Quick checks: the question card appears with the SAY that asks it ("Quick check. …"); the answer card replaces it
  at the first word of the next SAY block. No timer. Six in the video.
- Journey tracker at the top (twelve stops, the current one lit PINK): `web · phone book · door list A · door 443 ·
  seal · receptionist · clipboard · door list B · door 8080 · key reader · Bedrock + reranker · back`. Part 2 adds a
  second row of three hat icons (lit in S08–S09). Not on ponder cards, not on S14's test card.
- Season names: URL = street sign, DNS = phone book, ALB = receptionist (its desk), target group = clipboard, security
  group = door list (E8's fence), API-key check = key reader (E1's *bouncer* is the `Origin` check on `web`).
  Don't name the hats in Part 1: the desk and door lists "were built by Express" (a hat silhouette) until S08.
- Every time on screen is UTC with a small "UTC" label. Milestone ribbon: 11-11/11-12 (M3) through S11, 11-26 in S12,
  "M5" in S13.

Parts: **Part 1 · Getting there** = S01–S07 (where the request goes: addresses, doors, streets; ends on the whole
route drawn WHITE with the hook's 401 RED on the last door); **Part 2 · Who is allowed, and as whom** = S08–S14
(identities and keys).

Trims taken against the brief (word budget): S07's NAT toggle is one sentence; S07's Part-1 end frame doubles as its
recap; S11's Kubernetes strip is one sentence; S12's Compose-refuses beat is one sentence (the terminal stays on
screen); the "third name" of the key (the live test) is a footnote card in S10, not narrated. Never trimmed: S04's
break point, S05's two-row canary, S06's two 503s, S07's two door lists, S08's timeline, S10's 401-before-422,
S11's rerank column.

---

## S01 · Three calls, one URL — `s01_hook.py` · `ThreeCallsOneURL`

SHOW: Title card "To the cloud II" with the calendar ribbon at the bottom: cursor on 11-12, an "M3" stamp, a faint
RED "deleted 11-26" badge at the right end. Then a small diagram: GREY laptop on the left, a long PINK arrow to a
dashed ORANGE AWS building labelled `https://<SERVICE_URL>`; inside, a BLUE "retrieve" box with a RED stamp "deleted
11-26". Tag TEAM NOTES.
SAY: This is Milestone 3, the night of November eleventh into the twelfth. Our retrieve program is running in AWS, behind a public HTTPS address. A few minutes before four in the morning, UTC, the team shipped one more change: an API key.

SHOW: A GREY terminal (label "illustration of the team's notes, 11-12 after 03:56:17 UTC") types three calls, URL
always `<SERVICE_URL>`; each answer stamps a badge: `GET /health → 200 {"ok": true, … "loaded": true}` (WHITE) ·
`POST /retrieve (no key) → 401` (RED) · `POST /retrieve  x-api-key: •••• → 200  rerank_status "used"  reranked in 367
ms` (WHITE). Tag TEAM NOTES (`deploy/retrieve/README.md:366-374`).
SAY: Once that deploy had settled, three calls went to the same address. Slash health answered two hundred: alive, model loaded. Slash retrieve, with no key, answered four oh one. No. Slash retrieve with the key answered two hundred, reranked in three hundred sixty-seven milliseconds.

SHOW: The 367 is circled; a label slides under it: `rerank_latency_ms` = the reranker's time. A thin bar "whole trip
≈ 1,060 ms" appears beside it with the 367 as a slice. A chip: "two keyed calls that night: the server's
own log agrees (367, 388)" (`monitoring.md:237`; no p50/p95, n = 2).
SAY: Careful with that number. Three hundred sixty-seven milliseconds is how long the reranker took, not the whole trip. A whole trip at this task size took about a second. The team made that keyed call twice, and the server's own log saw both lookups, at three sixty-seven and three eighty-eight, so the client and the server agree. By the end of this episode, you'll be able to account for every millisecond.

SHOW: `RequestTrace` short form: seven vertical lanes (laptop `web` · phone book · load balancer, door 443 · task /
uvicorn, door 8080 · key reader, a small WHITE gate · Bedrock · reranker LIBRARY). Three traces drop down: the
`/health` trace stops at uvicorn (never reaches the gate); the 401 trace bounces off the WHITE gate, RED; the third
passes the gate, visits Bedrock and the reranker, returns WHITE. Then the YELLOW quick-check card q1.
SAY: Here are the three calls as traces through the pieces they pass. The health call stops at our server and never meets the key reader. The keyless call bounces off the key reader. The third passes, visits Bedrock and the reranker, and comes back. Quick check. Which of the three calls never touched Bedrock?

SHOW: Answer card: "Two: /health never calls AWS; the 401 stopped before any search." The two traces flash.
SAY: Two of them. Slash health never calls AWS at all, and the four oh one stopped before any search began.

SHOW: Card with the two questions, held all episode: "1 · Same address, three answers. Who said no?" "2 · How did a
password reach a computer nobody ever logged into?" Then the journey tracker strip fades in at the top, all stops
grey.
SAY: So, two questions for this episode. Same address, three answers: who said no? And how did a password reach a computer nobody ever logged into, without anyone typing it? To answer them, we'll follow one request out of the laptop, across the internet, past a receptionist and a door list, to the one line of our Python that said no.

---

## S02 · The phone book — `s02_dns.py` · `PhoneBook`

SHOW: Tracker lights "phone book". Left: E1's Compose phone book as a thumbnail (`retrieve → 172.x.x.x`), chip "same
idea · see E1". The thumbnail shrinks to a corner.
SAY: First stop: the phone book. The voice tool knows a name, but computers connect to numbers. In episode one, inside Compose, Docker kept a tiny phone book: the name retrieve pointed at one container. Out on the internet the idea is the same, but the book is much bigger.

SHOW: The PINK name `<name>.ecs.us-east-1.on.aws` (the `<name>` part a grey box). A GREY card "the resolver" on the
laptop. Three ORANGE desks, right to left under the name: `.aws` → `on.aws` → `ecs.us-east-1.on.aws`; a YELLOW
question token walks from the resolver to each desk, and each desk points to the next ("ask them").
SAY: Our address looks like this: a name we were given, then E C S dot us-east-1 dot on dot AWS. Before a single byte of our request leaves the laptop, the operating system asks a helper called the resolver: who is this? The resolver reads the name from right to left. One desk knows who runs dot AWS. That desk points to the one for on dot AWS. And the last desk, run by AWS, knows our name.

SHOW: The last desk returns a short stack of 2–6 address cards (blank `x.x.x.x` style, no digits), each with a small
TTL clock that starts ticking; PURPLE INFERRED tag "one address per load-balancer node · 2 to 6" with "settle at M5:
dig +short <SERVICE_URL>". A second lookup: the resolver answers from memory ("answered from memory", no desk lights).
SAY: It answers with a handful of addresses, not just one. Each most likely belongs to one node of the load balancer, standing in a different building of the region. We'll meet those buildings later. Each answer also has a shelf life, called the TTL. Until it runs out, the resolver answers from memory, so most lookups visit no desk at all.

SHOW: Note card: "AWS owns on.aws; Express gave our service a name under it — we never registered a domain" (TEAM
NOTES). Born-on chip "11-11 23:04:41 UTC · service created; Express sets up the load balancer and the URL". A
code_panel with the runbook's step 5 query (`… --query 'service.activeConfigurations[0].ingressPaths[0].endpoint' …`
and `case "$URL" in http*) ;; *) URL="https://$URL" ;; esac`), `deploy/retrieve/README.md:205-207`.
SAY: Notice that we never bought a domain. Express Mode handed us a name under AWS's own, the moment it set up the load balancer, just after eleven at night on November eleventh. The runbook's step five simply asked AWS for that name, and put HTTPS in front of it.

SHOW: Quick-check card q2.
SAY: Quick check. Does the phone book give out our container's address?

SHOW: Answer card "No: the receptionist's. The container stays behind the desk." The address cards get a small
"load balancer" label; the task is not in the book. Then the phone-book page gets a RED stamp "11-26: no answer"
(PURPLE INFERRED).
SAY: No. It gives out the receptionist's addresses. Our container's own address is never published. It stays behind the desk. And since November twenty-sixth, when the service was deleted, the name most likely doesn't answer at all.

---

## S03 · The sealed envelope — `s03_tls.py` · `SealedEnvelope`

SHOW: Tracker lights "door 443". Laptop on the left, the load balancer's door 443 (PINK) on the right. A PINK "phone
line" opens between them with two short ticks, label "connect" (no SYN/ACK jargon).
SAY: With an address in hand, the laptop dials door four forty-three on the load balancer, the standard door for HTTPS. That dial is called a connection, and it has to exist before any letter can travel.

SHOW: Between them a PINK cloud of strangers' routers labelled "café Wi-Fi · internet provider · routers". The YELLOW
letter (the HTTP request, five header lines + the MLTSS body) hovers at the laptop. Title "HTTPS = HTTP inside TLS".
SAY: But between the laptop and AWS, the letter passes through machines we don't own: the café Wi-Fi, the internet provider, routers in between. So it travels sealed. HTTPS is just HTTP inside an envelope called TLS. Sealing it takes four steps.

SHOW: Tracker lights "seal". Beat 1: a postcard flies right; written on the outside: "to: <name>.ecs.us-east-1.on.aws"
(label "the name, on the outside") and a short list "cipher options".
SAY: One. The laptop says hello, and writes the name of the site it wants on the outside.

SHOW: Beat 2: a WHITE card comes back, "issued to: *.ecs.us-east-1.on.aws", stamped by an issuer seal; the laptop holds
it against a small shelf of trusted stamps (label "trusted authorities, already on the laptop"), match → GREEN tick.
PURPLE INFERRED tag "AWS-managed certificate" with "settle at M5: curl -sv … | grep -E 'subject:|issuer:'". Small
chip: `express-service.json` — "no certificate field anywhere".
SAY: Two. The server shows a certificate: a card that says, I really am a name under E C S dot us-east-1 dot on dot AWS, stamped by an authority the laptop already trusts. Our runbook has no certificate step at all, so this card was most likely AWS's own.

SHOW: Beat 3: two paint pots, one on each side, each mixes in a private colour and sends a half-mix across; both end
with the same final colour; the final colour never crosses the gap (label "key exchange").
SAY: Three. The two sides agree on a secret without ever sending it, like two painters mixing the same colour from different ingredients.

SHOW: Beat 4: the YELLOW letter slides into an envelope; a WHITE padlock closes on it. The letter's lines (path,
headers, `x-api-key: ••••`, the question) blur. Outside stays readable: "to: <SERVICE_URL> · about 200 bytes".
SAY: Four. The letter goes in, and the envelope is sealed. From now on, the path, the headers, our key and the question are all hidden. Strangers can see that a letter went to that address, and roughly how big it was, but not what it says.

SHOW: The letter's header line `Connection: close` lights (chip "measured in E1"): the line hangs up after the
answer, and the four beats replay in miniature for a second lookup. Inset (MEASURED, label "re-enacted locally,
2026-11-30"): `curl -w … http://127.0.0.1:8081/health` printing `tls 0.000000` — "no envelope at home".
SAY: And this happens again for every lookup, because our client hangs up after each answer. At home on the laptop there is no envelope at all: timing a local call shows zero seconds spent on TLS.

---

## S04 · Where the seal breaks — `s04_tls_end.py` · `WhereTheSealBreaks`

SHOW: The sealed envelope crosses the PINK cloud (each router sees only "to: <SERVICE_URL> · about 200 bytes"),
arrives at the load balancer's desk; the padlock breaks into two halves that fall away (PURPLE INFERRED tag on the
break point: "TLS ends at the load balancer · settle at M5: describe-listeners, describe-target-groups"). Zoom into the
task: `cli.py:27` in a code_panel, `uvicorn.run("careonex_retrieve.app:app", host="0.0.0.0", port=args.port,
log_level="info")` circled; chip "no certificate argument"; MEASURED chip `grep -rn "ssl_certfile\|certfile" src/ →
nothing`.
SAY: So where does the envelope get opened? Not in our code. Our server is started with a host and a port, and nothing else: no certificate, no key file, no TLS at all. Nowhere in our source is there a certificate.

SHOW: The plain letter walks a short tunnel labelled "inside AWS's network (the VPC)" to door 8080 (`config.py:13`
`PORT … "8080"`, `express-service.json:9` `"containerPort": 8080`). Team diagram chip (TEAM NOTES,
`2-deployment-ecs-express.md:32`): `voice agent (laptop) --HTTPS--> load balancer --> Fargate task`, the `--HTTPS-->`
label circled on the first hop only.
SAY: The best explanation, and the team's own sketch draws it this way, is that the load balancer opens the envelope, reads the letter, and hands it on unsealed, inside AWS's network, to door eighty eighty. The sketch labels only the first hop as HTTPS.

SHOW: The plain letter at door 8080, the key line `x-api-key: ••••` readable, a small eye glyph above the desk.
SAY: Which means the load balancer can read everything in the letter, our key included. Is that a problem?
PONDER(8 s, "The load balancer can read our key.\nWhy is that acceptable here, and what\nwould you change if it weren't?")

SHOW: Answer card (three lines): "AWS's own machine · the plain hop stays inside our VPC · the task's door list
admits only the load balancer (INFERRED, S07)". Below: "If not: an HTTPS target group, a certificate in the
container (end-to-end TLS), and you look after that certificate."
SAY: It is AWS's own machine, the plain hop never leaves our private network, and the task's door list most likely admits only the load balancer. If that weren't enough, you would seal the last hop too, with a certificate inside the container, and then you would have to look after that certificate.

---

## S05 · Through the receptionist — `s05_alb.py` · `Receptionist`

SHOW: Tracker lights "receptionist". E8's desk and clipboard appear already built (chip "E8 built this desk · now we
walk through it"; a hat silhouette "built by Express"). New only: a **listener** card behind door 443 ("port 443,
HTTPS") and its one **rule** card "if Host is <SERVICE_URL> → target group" (PURPLE INFERRED, "settle at M5:
aws elbv2 describe-rules"), pointing to the clipboard (target group) with one row "task 172.31.x.x:8080" and a GREEN
state light. Course tag "AC215 L20 · 09:44 nginx: one public door".
SAY: Episode eight built this desk. Now we walk through it. Behind door four forty-three sits a listener, the rule book for that door. The rule we infer is simple: letters addressed to our name go to our clipboard, the target group, which lists our one worker at port eighty eighty.

SHOW: Tracker lights "clipboard". The plain letter arrives; the receptionist's eye reads only the `Host:` line (lit
PINK), matches the rule, looks at the clipboard, forwards the letter to the row. A RED crossed-out chip "who sent
it?" next to the desk.
SAY: The receptionist reads where a letter is going. It never checks who sent it.

SHOW: The two-row canary of the key deploy. UTC strip: 03:46:32 update sent · 03:47:01 new task · 03:55:26 old drained
· 03:56:17 steady. From 03:47:01 the clipboard holds two rows: "old task — no key check" and "new task — key check".
Visitor tokens: 5 % go to the new row for 3 minutes (E8's canary chip); at 03:55:26 the old row turns amber (draining)
and is removed. Tag TEAM NOTES (`README.md:366-371, 375-376, 383`).
SAY: And the clipboard isn't fixed. During the key deploy it held two workers for about eight minutes. The new one checks the key. The old one was built from code with no key check at all. For three minutes, five percent of visitors went to the new one. Then the old row drained, and at three fifty-five it was removed.

SHOW: Quick-check card q3: "At 03:50 a keyless /retrieve came back 200. Bug?"
SAY: Quick check. At three fifty, a keyless call to slash retrieve came back two hundred. Is that a bug?

SHOW: Answer card "No: the receptionist picked the old worker, whose code had no key check (INFERRED for any one
call)". A token lands on the old row, returns WHITE 200.
SAY: No. The receptionist most likely picked the old worker, whose code had no key check. That's why the team tested only after steady state, and why one address can give different answers, depending on the moment.

---

## S06 · The knock on /health — `s06_health.py` · `KnockOnHealth`

SHOW: A small robot arm on the desk knocks on the task's `/health` counter on a metronome; each knock drops a GREY
log line into a tray, the real uvicorn format (MEASURED, uvicorn 0.54.0, local): `INFO:     172.31.x.x:<port> - "GET
/health HTTP/1.1" 200 OK`. Code chip `"healthCheckPath": "/health"` (`express-service.json:7`).
SAY: How does the receptionist know a worker is healthy? It knocks, on the path we gave it: slash health. Each knock our server answers becomes one line in its log.

SHOW: The tray fills fast; a counter: "14,566 log lines · 8 lookups" (TEAM NOTES, `monitoring.md:231-232`) → "the 24 h
window, but the service existed ≈ 18 h" → "≈ 13 lines a minute" (MEASURED arithmetic). PURPLE: "mostly knocks"; then
several arms, one per load-balancer node, each knocking on its own (PURPLE "one knocker per node · settle at M5:
describe-target-groups, dig").
SAY: The team's log search found about fourteen and a half thousand lines in the eighteen hours the service had existed, against just eight real lookups. That's about thirteen lines a minute. Most of them are probably knocks, and each node of the load balancer likely knocks on its own.

SHOW: Birth timeline strip from E8 (23:09:43 steady state), then a RED 30-second band. The clipboard row stays GREEN;
a visitor gets the desk's own HTML page `503 Service Temporarily Unavailable` (RED) "while its routing for the new
host settled" (TEAM NOTES); PURPLE on the rule card "probably the listener rule or DNS settling". 30 s later the same
visitor gets our JSON. Then side by side: HTML 503 (from the desk) vs our JSON 503 `{"error":
"knowledge_base_unavailable", "message": "The knowledge base is not available."}` (from us). Chip "see E1".
SAY: Right after the first deploy, the team saw thirty seconds of the desk's own HTML page: five oh three, service temporarily unavailable. The worker was fine. The desk's route to our name was still settling. Rule of thumb from episode one: an HTML five oh three comes from the desk, and a JSON five oh three comes from us.

SHOW: `app.py:91-99` in a code_panel, `# ok stays true without the model` highlighted; `reranker.loaded` circled.
Course tag "AC215 L18 · 11:16 alive, then ready".
SAY: And our slash health is deliberately humble. It never calls AWS, and it stays OK even without the model. The reranker's loaded flag tells the difference.
PONDER(8 s, "Suppose /health checked Bedrock.\nWhat happens to the bill, and to the\nservice when Bedrock has a bad minute?")

SHOW: Answer: a GOLD meter ticking with each knock ("≈ 13 a minute, all day"); then Bedrock flickers RED, knocks fail,
the clipboard light goes RED, a visitor gets the HTML 503, ECS swaps the box. Card: "A health check tests this box,
not its dependencies."
SAY: Thirteen knocks a minute would bill Bedrock all day, lookups or not. And when Bedrock has a bad minute, the knocks fail, the desk marks a perfectly good worker unhealthy, visitors get the HTML five oh three, and ECS replaces a healthy box. A health check should test this box, not the things it depends on.

---

## S07 · The neighbourhood — `s07_vpc.py` · `Neighbourhood`

SHOW: Zoom out from the desk. A city map "region us-east-1" with six buildings (Availability Zones), each with its own
little power symbol. Glossary chip "Availability Zone = a building with its own power and network".
SAY: Where do the desk and the worker actually live? AWS's region, us-east-1, is like a city of separate buildings, called Availability Zones. Each has its own power and network, so a failure in one shouldn't take down another.

SHOW: E5's fenced account building (ORANGE dashed) fades in around a walled town, "default VPC"; six pale ORANGE
street strips, one per building, labelled `us-east-1a … f` (PURPLE INFERRED "one subnet per building"); one
**internet gateway** at the wall. Field note card: "networkConfiguration left out on purpose → the default VPC's
public subnets" (`README.md:50`; `as-built/README.md:44-47`: "six public subnets"). Tag TEAM NOTES.
SAY: Every AWS account gets a default VPC there: a private, walled town. Ours had six public subnets, most likely one street per building. Public means the street has a road to the internet gateway, the town's gate to the outside. The team left the network section out of the request on purpose, so Express used exactly this town.

SHOW: The desk's nodes appear as ORANGE dots in 2+ streets (linked to S02's address cards); the BLUE task in one street.
SAY: The load balancer stands in several buildings at once. Those are the handful of addresses the phone book returned. Our worker, the task, stands in one street.

SHOW: Inset: E1's Docker porter on the laptop forwarding `127.0.0.1:8080` → "here: no porter". Fargate plugs a network
card (ENI) into the task's street; three things hang on it: the private address `172.31.x.x` (the one the clipboard
lists), a public address (a GOLD coin, PURPLE INFERRED), and door list B (security group).
SAY: On the laptop, Docker's porter forwarded a port into the container. Here there is no porter. Fargate plugs a network card for the task into its street. Three things hang on that card: the private address the clipboard lists, a public address, and a security group, which is a door list.

SHOW: GOLD coins on every public address, each dripping `$0.005/h`; a counter animates `$0.015–0.035/h ÷ $0.005 = 3–7
addresses` → "2–6 desk nodes + 1 task" (MEASURED arithmetic on `README.md:67`).
SAY: Every public address costs half a cent an hour, used or not. The runbook's own estimate works out to three to seven addresses: two to six for the desk's nodes, and one for the task.

SHOW: A RED stranger's arrow appears outside the wall, aimed at the task's public coin, door 8080. Freeze.
SAY: So here is a puzzle. The task had a public address of its own. Could a stranger skip the receptionist, and knock on eighty eighty directly?
PONDER(8 s, "The task had a public address.\nCould a stranger skip the receptionist\nand knock on 8080 directly?")

SHOW: Tracker lights "door list A", then "door list B". Two door lists on the route: list A clipped to the desk's card
"443 ← anyone", checked when 443 is dialled, before any TLS; list B on the task's card "8080 ← only the desk's
group", checked at 8080 after the receptionist (both PURPLE INFERRED, "settle at M5: describe-security-groups"). The
stranger's arrow bounces off list B before any handshake. Small chip: "and /retrieve still wants the key".
SAY: Not if the door lists do their job. There are two on our route. The load balancer's list is checked the moment you dial four forty-three, before any envelope is sealed, and it most likely says: anyone may. The task's list is checked at eighty eighty, and most likely says: only the load balancer may. So a stranger aiming straight at the task is turned away before a handshake even starts. And even then, slash retrieve would still want the key.

SHOW: The L16 toggle: the task slides into a new private street; its coin disappears; its road out passes a NAT
gateway booth with its own GOLD meter (PURPLE price). Course tag "AC215 L16 · 03:45 private subnets, route tables and
NAT". Then a card: "why the plain last hop is fine here: inside our VPC · between two door lists" (PURPLE).
SAY: The course's lecture sixteen shows a stricter layout: the task in a private street with no public address, its road out through a NAT gateway. Safer, and one more hourly meter. For one course service with a key at the door, public streets were the pragmatic choice. And the unsealed last hop runs between two door lists, inside our own town.

SHOW: Part-1 end frame: the whole route WHITE from `web` to door 8080 (phone book, door list A, door 443, seal,
receptionist, clipboard, door list B, door 8080), every tracker stop ticked, and the hook's 401 RED on the last door.
Caption: "The 'no' came from inside the box — and so did a key nobody typed." Part-1 end card.
SAY: Here is the whole route so far. The phone book, door list A, the seal, the receptionist, the clipboard, door list B, door eighty eighty. Every one of them let the request through. The no came from inside the box, and so did a key nobody typed.

---

## S08 · Three hats, one start-up — `s08_hats.py` · `ThreeHats`

SHOW: Part-2 title card "Who is allowed, and as whom". Then `express-service.json:3-5` (three role ARNs with
`<TEAM_ACCOUNT_ID>`) in a code_panel; the three names lift off and become three WHITE hats on pegs above a timeline
with two segments: "11-11 23:04" and "11-12 03:46 → 03:56" (UTC). The tracker's second row of three hat icons appears.
SAY: Part two: who is allowed, and as whom. Our express service JSON names three roles, and now we can see why there are three. Each role is a hat that a machine, not a person, puts on. And each is worn by a different machine, at a different moment.

SHOW: Beat 1 at 23:04:41: the infrastructure hat (`AC215-EcsInfrastructureRoleForExpress`, padlock on the brim
`ecs.amazonaws.com`, crown "AWS managed policy for Express") drops on an ORANGE "ECS" robot, which builds the desk,
the clipboard, the door lists, the scaling dial 1/1 and the alarm.
SAY: The first is the infrastructure hat. ECS itself wears it whenever the service is created or changed. On November eleventh, just after eleven at night, it built the load balancer, the target group, the door lists, the scaling rule and the rollback alarm.

SHOW: Beat 2 at 03:47:01: the execution hat (`AC215-EcsTaskExecutionRole`, padlock `ecs-tasks.amazonaws.com`) drops on
an "ECS agent" robot; its four crown lines light as it works: `EcrLogin` (a login slip) → `PullCourseImages` (GREEN
slabs slide off the `ac215-retrieve` shelf) → `InjectCourseSecrets` (it walks to the Secrets Manager locker, returns
with a WHITE key glyph and hangs it on the container wall as `CAREONEX_API_KEY`) → `ContainerLogs` (the container's
stdout pipe plugged into a log book). Tag READ IN CODE (`AC215-EcsTaskExecutionRole.policy.json:5-43`) + TEAM NOTES
(`README.md:369`).
SAY: The second is the execution hat. The ECS agent that starts our box wears it. At three forty-seven, for the key deploy, the agent used it four times: it logged in to the image shelf, pulled our image, fetched the secret from its locker, and connected our printed output to the log book. All of that happens before our code runs.

SHOW: The BLUE container lights up; a log line types: `cross-encoder reranker loaded … load_ms=4452` (chip "11-11
figure", TEAM NOTES `README.md:265-266`); the clipboard row turns GREEN.
SAY: Only then does our Python start. On the first night, loading the reranker model took about four and a half seconds, and then the knocks were answered.

SHOW: Beat 3: the task hat (`AC215-EcsTaskRole`, padlock `ecs-tasks.amazonaws.com`) settles on the container. On the
first lookup three PINK envelopes leave, each wearing the hat: STS `GetCallerIdentity` ("whose account?"), S3
`GetObject config/knowledge-base.json` (`ReadCourseBuckets`), Bedrock `Retrieve` (`KnowledgeBaseRetrieve`). A second
lookup sends only the Bedrock envelope; cache stickers on the first two (`config.py:27-29, 36-46`, `lru_cache`).
SAY: The third is the task hat, worn by our running Python. Whenever retrieve calls AWS, the call is signed with this hat's temporary keys. On the first lookup that's three calls: S T S, to ask which account this is. S3, to read the knowledge base pointer. And Bedrock, to search. After that, only Bedrock, because the first two answers are remembered.

SHOW: Code inset `config.py:21-24` (`boto3.Session(region_name=REGION)` — no profile, no key); split: left "laptop:
your SSO badge via the mounted ~/.aws" (WHITE badge with an 8-hour clock), right "task: the hat's keys" with a PURPLE
note "boto3 finds them at the container's credentials address (INFERRED, standard AWS behaviour)".
SAY: On the laptop, that same code used your SSO badge, through the mounted AWS folder. In AWS there is no laptop and no profile, and the code doesn't change. Boto3 looks for keys in a fixed order, and inside the task it most likely finds the hat's keys at a private credentials address.

SHOW: Zoom on the brims: infrastructure padlock `ecs.amazonaws.com`; execution and task padlocks
`ecs-tasks.amazonaws.com`; a condition tag on each "only from account <TEAM_ACCOUNT_ID> · only from ECS in us-east-1"
(callback E5). Chip "who may hand these hats to ECS? You — PassRole, see E5".
SAY: Look at the brims. The builder hat trusts ECS itself. The other two trust the part of ECS that runs tasks. And every trust names our account, so nobody else's ECS can wear our hats. Who may hand these hats to ECS in the first place? That was PassRole, in episode five.

SHOW: Footnote card on the task hat's crown: "also allowed: reading ac215/* secrets, the Nova Sonic stream — never used
by retrieve" (MEASURED: `grep -rn secretsmanager src/retrieve` → nothing). Course tag "AC215 L14 · 15:13 who may call
it, and who it runs as": two labels, "the key: who may call" and "the task hat: what the service may do".
SAY: One footnote. The task hat is also allowed to read our secrets, but our Python never does, because the execution hat already delivered the key. This is lecture fourteen's distinction, in AWS words. The key decides who may call the service. The task hat decides what the service may do. Now a puzzle. Suppose the execution hat lost its permission to open the locker, and we redeployed. When would it fail, and what would a caller see?
PONDER(8 s, "Remove InjectCourseSecrets from the execution role\nand redeploy. When does it fail, and\nwhat does a caller see?")

SHOW: Answer: the timeline replays beat 2; the agent reaches the locker and is refused (RED); the new container never
lights; the clipboard keeps the old row (chip "E8: the deploy gives up"); in a dashed "no old task" variant a
visitor gets the HTML 503 (PURPLE INFERRED). Caption "our Python never sees it".
SAY: It fails at task start, before our code runs. The agent can't redeem the secret, so the new task never starts. With no new healthy worker, the deploy gives up and the old task keeps serving, as in episode eight. With no old task, callers would get the desk's HTML five oh three. Our Python never sees it. The failure belongs to the execution hat.

---

## S09 · A key in a locker — `s09_secret.py` · `SecretJourney`

SHOW: `SecretJourney`, server lane (top). A GREY terminal types step 9 (`README.md:397-398`): `SECRET_ARN=$(aws
secretsmanager create-secret --name ac215/retrieve-api-key --secret-string "$(openssl rand -hex 24)" --query ARN
--output text)`; the inner `$(openssl rand -hex 24)` is drawn as a closed box; 48 dots (count MEASURED, characters
never shown) fall into a WHITE-padlocked locker labelled `ac215/retrieve-api-key` (born-on chip "11-12 02:02 UTC").
SAY: So how did the key get into the box? It was never typed, pasted or committed. At two in the morning, UTC, one command rolled twenty-four random bytes, forty-eight characters, and wrote them straight into Secrets Manager, a locker AWS keeps. It did that inside a nested command, so the value never even reached the screen.

SHOW: The locker hands out a claim ticket: `arn:aws:secretsmanager:us-east-1:<TEAM_ACCOUNT_ID>:secret:ac215/retrieve-api-key-<6 random>`
(the random tail highlighted).
SAY: What came back was a claim ticket: the secret's ARN, its full address, with a random tail that AWS adds. A ticket can be written anywhere, because it isn't the secret.

SHOW: `express-service.json:20-25` in a code_panel; the ticket glues into `"valueFrom": "<API_KEY_SECRET_ARN>"`. Then
the task definition under a magnifier: `CAREONEX_API_KEY ← <ticket>`, "no value here". Born-on chips in UTC order:
secret 02:02 → key check `5eba552` 03:33 → `secrets` block `0d0ce6f` 03:45 → deploy 03:46:32.
SAY: The ticket, not the key, went into our JSON, under secrets. So the task definition holds a ticket too. Anyone reading our repository, our image or the task definition finds only a ticket.

SHOW: The execution hat (from S08) walks to the locker at 03:47:01, redeems the ticket, and hangs the WHITE key glyph
`••••` inside the container as an environment variable `CAREONEX_API_KEY` (`api/auth.py:18`).
SAY: Only when a task starts does the execution hat walk to the locker, redeem the ticket, and hang the key inside the box, as an environment variable called CareOneX API key.

SHOW: Quick-check card q4: "Where is the key written in our repository?"
SAY: Quick check. Where is the key written in our repository?

SHOW: Answer card "Nowhere: only a placeholder for the ticket." Then, at the locker, the identities allowed to open
`ac215/*` lockers stand in a row: the two ECS hats, SageMaker's hat, and a WHITE badge "every teammate's SSO badge"
(chip "see E5"). PURPLE INFERRED chip "a rotated secret reaches only new tasks". GOLD chip "$0.40 / month while it
exists". Course tag "AC215 L23 · 21:53 secrets and the runner".
SAY: Nowhere. Only a placeholder for the ticket. Redeeming the ticket takes an identity in our account that may open A C two fifteen lockers: the two ECS hats, SageMaker's hat, and every teammate's SSO badge, including yours. That's why episode five says never to print it. One more consequence, most likely: change the secret, and nothing happens until a new task starts. The locker costs about forty cents a month while it exists.

---

## S10 · The key reader — `s10_key_reader.py` · `KeyReader`

SHOW: Tracker lights "key reader". Inside the task: behind door 8080, counters in a row with signs: `/health`, `/`,
`/docs` (no key reader); `/retrieve`, `/rerank`, `/corpus` sharing one WHITE key-reader figure. `api/auth.py:27-33`
in a code_panel, line 32 (`secrets.compare_digest`) highlighted. Chip "see E1 · the bouncer is a different guard
(the Origin check on web)". Born-on chips: "the plan: 87fd0ac · Conny · 11-11" and "built: 5eba552 · 11-12 03:33 UTC
· objective 5".
SAY: Here is the no from the hook. It came from a seven-line function of our own Python, called require API key. The plan you wrote asked for it, and the objective five commit built it.

SHOW: `app.py:102, 114, 137` (`dependencies=[Depends(require_api_key)]`) flash on each guarded counter; the keyless
counters light GREY "no AWS here" (MEASURED: four keyless routes incl. `/openapi.json`).
SAY: FastAPI lets us hang a check in front of any route. Slash retrieve, slash rerank and slash corpus each have one. Slash health, the home page and the docs pages don't, and none of those touches AWS.

SHOW: Stopwatch beat: a naive comparer reads a guess character by character and stops at the first mismatch; a
stopwatch above shows a longer time when more leading characters were right (RED "leaks how close you are"); then
`compare_digest` reads every character regardless, the stopwatch shows the same time each try (GREEN).
SAY: The check reads the x API key header, reads the environment variable, and compares them with compare digest. Why not a plain equals? A plain comparison stops at the first wrong character, so it answers slightly faster the more wrong a guess is. Over many tries, that leaks how close you are. Compare digest always reads to the end.

SHOW: Order beat: an envelope with no key and a malformed body meets the key reader first → 401; the form-checker
behind it (422) never looks. Then a MEASURED terminal (label "re-enacted locally, 2026-11-30 · mock mode · practice
key"): `/health → 200`; `/retrieve` no key → `401 {"error":"unauthorized","message":"Missing or wrong x-api-key
header."}`; no key + bad body → **401**; key + bad body → 422. Chip "the form itself is public: GET /docs, /openapi.json".
SAY: And the key reader stands before the form checker. Re-enacted on a laptop with a practice key, no key and a broken body gets four oh one, not four twenty-two. Only with the right key do you learn that the body is wrong. The form itself is no secret, though: the docs page publishes it.

SHOW: Client lane of `SecretJourney` (bottom): `docker-compose.cloud.yml:4-5` as quoted text in a code_panel (label
"whoever ran just ui-cloud · INFERRED: Conny or her agent session"; the value box stays closed) → Compose copies it
into `web` → `retrieval.py:30-33` (`if os.environ.get("CAREONEX_RETRIEVE_API_KEY"): headers["x-api-key"] = …`) writes
it on the envelope → sealed → opened at the desk → the key reader. Two name tags swing at the meeting point:
`CAREONEX_API_KEY` (compared) and `CAREONEX_RETRIEVE_API_KEY` (sent); a smaller third tag "the live test borrows the
server's name" (`test_live_api.py:15-16`).
SAY: Now the other side. The voice client reads a different variable, CareOneX retrieve API key, and writes it on the envelope. One name is compared, one is sent, and the same value must sit in both.
PONDER(8 s, "Why does the server's variable name\ndiffer from the client's?")

SHOW: Answer card; then the E11 chip: `tests/integration/test_voice_to_retrieve.py:33-40` with the two `setenv` lines
(`# the server requires it` / `# the client sends it`). Tag MEASURED "5 auth unit tests pass".
SAY: They live in different programs on different machines. One holds the value to compare, the other the value to send, and nothing forces their names to match. Each side's unit tests fake the other side, so only a test that runs both ends together would notice if one name drifted. That's the integration test in episode eleven.

SHOW: Footnote card: `auth.py` "no key configured → check off (startup warning)"; `docker-compose.yml:101-104`
`127.0.0.1:8080:8080` with its comment (born-on `49d9253` · Conny · 11-23).
SAY: One honest footnote. With no key configured, the check is simply off. That's how just up runs on your laptop, and why its port is fenced to one two seven dot zero dot zero dot one.

---

## S11 · The whole trip, timed — `s11_trip.py` · `TripTimed`

SHOW: `RequestTrace` in full, top to bottom, with a ms ruler on the left edge; the tracker lights each stop in turn:
`web` sends → phone book (tiny, "usually from memory") → door list A ✓ → connect + seal (small, "every lookup") →
receptionist → clipboard → door list B ✓ → door 8080 → key reader ✓.
SAY: Now the whole trip, timed, with the team's own measurements at four vee CPUs. The laptop sends. The phone book usually answers from memory. Door list A lets the dial through. Connect and seal, again for every lookup. Then the receptionist, the clipboard, door list B, door eighty eighty, and the key reader.

SHOW: The handler → Bedrock lane: two parallel ORANGE arrows ("main search", "curated summary search", chip "see E4")
→ ≈ 354 ms; reranker sub-lane: 10 candidate cards in, 5 out → ≈ 559 ms; the JSON answer climbs back up the lanes.
Tag TEAM NOTES (medians of 20, `README.md:241-251`).
SAY: Then the handler. For our MLTSS question it runs two Bedrock searches at once, the main one and the curated summary. The searching took about three hundred fifty-four milliseconds. Then the reranker sorts ten candidates and keeps the best five, in about five hundred fifty-nine.

SHOW: `LatencyBudget`: a bar 0 → 12,000 ms with the request as a thin sliver; zoom ×10 to 0 → 1,200 ms; stacked blocks:
"everything else ≈ 150 ms" (PINK, hatched, fuzzy edges; label "arithmetic on medians: a rough budget"; PURPLE split
inside it: connect, TLS, desk, the slower search's wait, handler, JSON), Bedrock ≈ 354 ms (ORANGE), rerank ≈ 559 ms
(light BLUE); total tick at ≈ 1,060. A RED dashed line at 1,000 ms over the rerank block: "rerank deadline".
SAY: Together that's about nine hundred thirteen. The client measured about one thousand and sixty from end to end. So everything we drew in part one, the phone book, the connection, the seal, the receptionist and the trip back, costs roughly a hundred and fifty milliseconds. That's a rough budget, arithmetic on medians, and it also holds the handler, the JSON, and the wait for the slower of the two searches.

SHOW: A second bar slides in beneath, "2 vCPU": ≈ 150 + 378 + 976 ≈ 1,500, its rerank block brushing the deadline
line, with "4 of 20 fell back" chips. Quick-check card q5.
SAY: Quick check. At two vee CPUs, the whole trip took about one and a half seconds. Network or CPU: which one made it too slow?

SHOW: Answer card "CPU". The two fuzzy PINK blocks glow together ("about the same both times"); the two rerank blocks
pulse: 976 → 559 ms, fallbacks 4/20 → 0/20.
SAY: CPU. The leftover was about a hundred and fifty milliseconds both times. What clearly changed is the rerank column: nine hundred seventy-six milliseconds down to five hundred fifty-nine, and fallbacks from four in twenty to none. At two vee CPUs, the reranker sat right on its one-second deadline. That's why the team doubled the task size, instead of hunting for network savings.

SHOW: Zoom back out to the 12,000 ms bar: a GREY marker "voice client timeout 12 s" (`careonex_voice/config.py:10`)
far to the right of the 1,060 sliver. Side card from the voice code: `# a single call already takes ~1.2 s against the
1 s turn target` (`retrieval.py:78-79`).
SAY: The voice tool would wait up to twelve seconds before giving up, more than ten times the actual trip. A phone conversation can't wait that long. The code itself notes that a single lookup already overshoots the one-second turn target.

SHOW: Chip "first lookup after a start: + STS + S3 (cached afterwards)". A one-line strip (course tag "AC215 L22 ·
21:57 the journey of one click"): "Ingress → Service → Pod" over "ALB → target group → task".
SAY: The very first lookup after a start also pays for the S T S and S3 calls, once. And in lecture twenty-two's Kubernetes words, this is the same journey: ingress, service, pod, here a load balancer, a target group, and a task.

---

## S12 · The laptop end — `s12_switch.py` · `OneSwitch`

SHOW: Milestone ribbon jumps to 11-26. `OneSwitch`: E8's two panels appear already built (2 s). `docker-compose.cloud.yml:9-14`
in a code_panel with the URL masked (`https://<SERVICE_URL>`), lines 10 and 14 (`${CAREONEX_RETRIEVE_API_KEY:?export
… first}`) highlighted; chip "E8's diff strip had two lines: here is why the second had to exist". A MEASURED
terminal: without the key, Compose refuses ("required variable CAREONEX_RETRIEVE_API_KEY is missing a value").
Born-on chip `49e96d7` · 11-12 03:48 UTC.
SAY: Back on the laptop. Episode eight showed the two lines Milestone 3 changed in the compose files: one address, and the key. Now you know why the second had to exist: our key reader wants it, and without it, Compose refuses to start.

SHOW: The three-arrow frame, in the season's three line styles: browser ↔ `web`, a WebSocket double line on the
laptop; voice agent ↔ Bedrock runtime, a thick PINK sealed "phone line" (Nova Sonic, unchanged since M2); `web` →
retrieve, a thin REST arrow that now leaves the laptop through the load balancer, a new sealed envelope per lookup.
Caption "M3 moved one arrow out of three".
SAY: A real call in just U I cloud holds three conversations at once. The browser talks to web over a WebSocket, on your laptop. The voice agent talks to Nova Sonic over a sealed stream to AWS, exactly as in Milestone 2. And each lookup now leaves the laptop as its own sealed request to the load balancer. Milestone 3 moved one arrow out of three.

SHOW: The far end (the AWS building) fades to dashed with the RED "deleted 11-26" stamp; the thin REST arrow hangs in
the air; RED "fail to connect" (TEAM NOTES, `README.md:186-189`).
SAY: The service was deleted on November twenty-sixth. So just U I cloud and just smoke cloud now call a name that no longer answers, and they fail to connect.

---

## S13 · A to-do list for M5 — `s13_m5.py` · `RunbookFreshShell`

SHOW: Ribbon cursor on "M5". `RunbookFreshShell`: a GREY terminal (label "a fresh shell") and, to its right, a shelf of
shell variables `ACCT`, `REGISTRY`, `TAG`, `SVC`, `SECRET_ARN` that fill as steps run top to bottom. At step 4 the
`sed` line (`README.md:184`) pulls `${SECRET_ARN}` from an empty slot; the output JSON line `"valueFrom": ""` turns RED
(MEASURED, label "re-enacted in an empty shell, 2026-11-30").
SAY: Milestone 5 plans to rebuild this service from the runbook. So let's run it the way the next person will, in a fresh terminal. At step four, the command that fills in our JSON reads a variable called secret ARN. In a fresh shell it's empty, so the ticket is filled with nothing.

SHOW: Quick-check card q6: "Why did nobody notice?"
SAY: Quick check. Why did nobody notice?

SHOW: A small UTC strip: 11-11 23:04:41 the only create (step 4, before the edit) · 11-12 03:45:22 `0d0ce6f` edits step 4
· 03:46:32 the key deploy goes through **step 8**, which looks up `SECRET_ARN` itself (`README.md:277`). Label "latent:
step 4 has not run since the edit".
SAY: Because step four hasn't run since that line was added. The only create ran at eleven at night, and the edit came four and a half hours later. Every later deploy, the key deploy included, went through step eight, which looks the ticket up itself.

SHOW: Step 6's test loop (`README.md:229-233`): arrows to `<SERVICE_URL>` with no key → four RED 401s → `KeyError:
'rerank_status'`.
SAY: Step six has a second surprise. Its test loop sends no key, so once the key exists, every call is a four oh one, and the little check that prints the rerank status crashes.

SHOW: Checklist card (each line a mini errata card): 1 · define `SECRET_ARN` (the `describe-secret` line) before step 4;
2 · add `-H "x-api-key: $CAREONEX_API_KEY"` to step 6's loop; 3 · `/api/status` probes port 80 for an `https` URL
(`server.py:61`, `urlparse(...).port or 80` → 80, MEASURED; PURPLE "port 80 may not exist on the desk · settle:
describe-listeners") → use 443 for https; 4 · while it exists, settle the PURPLE tags: `curl -sv`, `describe-listeners`,
`describe-rules`, `describe-security-groups`, `dig`. Chip "the stale host defaults: see E8's errata".
SAY: So here is the to-do list. Define the secret ARN before step four. Add the key to step six's test. Make the web page's status light for retrieve knock on port four forty-three for an HTTPS address, not port eighty, which may not even exist on the desk. And while the service exists, run the few read-only commands that settle every purple tag. None of this is hard, and all of it is cheaper before the meter starts.

---

## S14 · Recap: one request, three hats, one key — `s14_recap.py` · `RecapAndTest`

SHOW: `RequestTrace` replayed at 4× speed with every hop labelled by its season name: phone book, door list A, sealed
envelope, receptionist, clipboard, door list B, key reader; the three hats hover over the moments they act; the key
glyph travels its two lanes.
SAY: One more time, the whole trip. A name in the phone book. Door list A, at four forty-three. The sealed envelope, opened at the receptionist. The clipboard. Door list B, at eighty eighty. And the key reader.

SHOW: The hook's two question cards return, each now with its answer: "1 · Not AWS: require_api_key, seven lines of our
Python" · "2 · The execution hat redeemed a ticket at start-up".
SAY: So, who said no? Not anyone in AWS. A seven-line function of our own Python, behind a receptionist who lets everyone in and a door list that admits only the receptionist. And the key reached the box because the execution hat redeemed a ticket at start-up, never because anyone typed it.

SHOW: A 15-second "If the TF asks" card with two answers: "Strangers: the load balancer lets everyone in; our key check
at /retrieve stops them; the key came from Secrets Manager at task start." and "Cloud deployment: one ECS Express task
behind an ALB in M3, deleted 11-26, recreated in M5."
SAY: If a teaching fellow asks why strangers can't use the service, that's your answer: the load balancer lets everyone in, our key check stops them, and the key came from Secrets Manager at task start. If they ask where the cloud deployment is: one ECS Express task behind a load balancer in Milestone 3, deleted on November twenty-sixth, to be recreated in Milestone 5.

SHOW: Chip: "the README lines still advertising the deleted URL : an M4 fix, not only M5".
SAY: Milestone 4 runs on the laptop, and the README lines that still advertise the deleted address are worth fixing before the Milestone 4 deadline, on December first.

SHOW: "Test yourself" card, eight questions (BRIEF "Recap"): 1 order the hops and nickname each · 2 two 503s, who sent
each · 3 where the padlock breaks, and the evidence · 4 the three hats, their wearers, one thing each did on 11-12 ·
5 the key from openssl rand to compare_digest, ticket vs value · 6 why /health is keyless and never calls Bedrock ·
7 354 + 559 + ? = 1,060, and why CPU · 8 three things M5 must fix.
SAY: Pause here, and try these eight questions on your own.

SHOW: Milestone ribbon: 11-11 built · 11-12 key · 11-26 deleted · 12-01 M4 due (laptop only) · M5 rebuild. Next-episode
chip: "E10 · Watched and billed".
SAY: Next time: the log lines this box printed, and the dollars it cost.
