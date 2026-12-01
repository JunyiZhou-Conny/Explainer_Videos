# CareOneX S2 E5 · One badge — script & visual plan (v1)

Series: *CareOneX, season 2* (`videos/careonex-series/SEASON2.md`, section "E5"). Watch after E0 and E1; E6 is not
needed (S05 opens with a short container gloss and a "see E6" chip). Plan and every fact: `BRIEF.md` (this folder;
binding, including its conflict table and "Things never to do"). Evidence per on-screen fact: `SOURCES.md`.

Audience: Conny first (knows RAG deeply; has typed `aws sso login --profile careonex-team` and `just up`; has seen
`ExpiredToken`; new to the account, IAM and the service names), then any teammate who knows Python and RAG. Goal:
after E5 she can explain account / region / IAM with our account and say the naming fence in one breath; walk the
ten stations of the SSO login; tell permission set, role and profile apart; read one Allow and one Deny and run the
evaluator; say why FullAccess was declined; explain hats, PassRole and the confused deputy; sort every service into
the atlas's shelves with its meter; explain the voice quirk and why a bucket name is never shown.

**Narrated.** SAY lines are spoken (Kokoro `af_heart`, 0.95×, quiet music bed) and shown as subtitles (Chinese above,
English below). Repo facts at CareOneX `milestone4` @ `b75a300` (2026-11-28); MEASURED = the brief's offline
measurements of 2026-11-30 (rulebook size, simulation counts, `docker compose config`, greps), no AWS.

Source tags: READ IN CODE · TEAM NOTES · MEASURED · INFERRED (PURPLE, filled) · `illustration` stamp for every
console-like view.
Colours (BRIEF "Colours"): the account = ORANGE dashed outline; glass wall = pale WHITE translucent panel;
production's side dimmed ORANGE with blurred `careonex…` stubs and a "Nadir's business" plaque · AWS services ORANGE
boxes tagged AWS · badge, hats, padlock WHITE · laptop, `~/.aws`, terminal GREY · our containers BLUE, a library inside
lighter BLUE (LIBRARY) · stored data (buckets, vector bucket, ECR images, token-cache file) GREEN · signed requests,
routes, the mount tunnel PINK arrows with a YELLOW envelope · the season question YELLOW · money GOLD (coin slot,
stopwatch, taxi meter, shelf rent) · AccessDenied, expiry, stale lines RED · deleted things dashed with a RED stamp
"deleted 11-26" · INFERRED PURPLE · on the ribbon: Nadir GOLD, Conny `#9FB4FF`, Marco TEAL, Caroline PINK, Helen
GREY. Never TEAL outside Marco's lane. Policy JSON in `code_panel()`: `"Allow"` WHITE, `"Deny"` RED, resource
patterns GREEN, the `ac215-` prefix underlined YELLOW.

Conventions (as in S2 E6):
- Every spoken sentence starts with a capital letter or a digit (sentence split = TTS gaps, subtitle cues and the
  Chinese alignment). No backticks or parentheses in SAY.
- Spoken forms: "ac215" (lexicon: "A C two fifteen"), "ac215 dash something", "CareOneX dash something",
  "careonex-team" (lexicon), "your dot AWS folder" for `~/.aws`, "U S East one", "STS", "SSO", "ECS", "ECR", "I D".
  ARNs, hashes and the account number are never read aloud; the screen keeps exact spelling with placeholders.
- Authorship (BRIEF "Framing"): "you" for the `just up` gate (`3fa3d40`), mock mode's empty volume list (`e1c28af`)
  and moving the preflight into the provider registry (`f830a56`); "Nadir" for the permission set, the roles and the
  simulation. Never imply Conny wrote the policy.
- `PONDER(n s, "question")`: after that SAY block, `pause_and_ponder(self, "question", seconds=n)` (silent YELLOW
  timer); the card is removed at the start of the next block, whose SAY gives the answer. Five in the video.
- Quick checks: the question card appears with the SAY that asks it; the answer card replaces it at the anchor word
  of the answer ("No.", "Neither.", "Nothing.", …). No timer.
- Journey tracker at the top (Part 1, the ten stations): `1 invite · 2 configure sso · 3 sso login · 4 token cache ·
  5 STS 8 h · 6 caller identity · 7 just up gate · 8 ~/.aws mount · 9 SDK signs · 10 ECS hat`. Part 2 switches to the
  doors: `people · data · models · compute · operations`. Not on S01's first block, ponder cards or S16's card.
- Placeholders only: `<TEAM_ACCOUNT_ID>`, `<PORTAL_URL>`, `<KB_ID>`, `<SERVICE_URL>`, `<you>`,
  `AWSReservedSSO_AC215_<…>`. Production names only as blurred `careonex…` / `Careon…` stubs; production rooms only
  by generic kind.

Parts: **Part 1 · The badge** = S01–S09 (a person's badge); **Part 2 · The doors** = S10–S16 (a machine needs one).

Decisions against the brief's scene plan (recorded for REVIEW.md): the brief's S05 (430 words, eight beats) is split
into **S05 · The badge enters a container** (tunnel, ladder, read-write P2, two containers P1) and **S06 · Three
switches and a signed envelope** (mock / Windows / ECS toggles, the question's two flights, SigV4), so every later
scene number is the brief's plus one. Trims from the brief's list: S12's prefix list (on screen only), S13's then-vs-now strip (on screen only), S14's grey-shelf
reasons (on screen only, one word each), the S06 errata chip kept on screen only. q1′ (S02) and q1 (S08) both kept.

---

## S01 · Signed in, and not — `s01_hook.py` · `SignedInAndNot`

SHOW: Calendar ribbon at the bottom, cursor on 09-29 "M1". A GREY terminal types line 1:
`aws sts get-caller-identity --profile careonex-team` → GREEN JSON; the `Arn` line shows a 12-digit-looking grey
blur that wipes to `arn:aws:sts::<TEAM_ACCOUNT_ID>:assumed-role/AWSReservedSSO_AC215_<…>/<you>` (no real digits ever
drawn: start from `############`). Tag TEAM NOTES (`TEAM_SETUP.md:608-612`).
SAY: Three lines, one laptop, one afternoon. In the first, you ask Amazon who you are, and it answers. You are signed in.

SHOW: Line 2: an `illustration` list panel (stamp ILLUSTRATION) titled "log groups · load balancers"; rows
`/ac215/retrieve…`, `ac215-…`, and between them two blurred rows starting `careonex…` and `Careon…`. Small GREY
subtitles (no narration): "log group = a folder of printed lines (E10)", "load balancer = the receptionist in front of
a cloud service (E9)". A cursor clicks a blurred row → RED `AccessDeniedException`. Tag TEAM NOTES
(`TEAM_SETUP.md:474-476`).
SAY: In the second, you list the log groups and load balancers in our account. Between our own names sit names you never made, starting with CareOneX. You try to read one line from one of them. Access denied.

SHOW: Line 3: `uv run careonex-voice` → the five-line message in RED/WHITE:
`Set AWS credentials first (this API does not accept Bedrock API keys):` / `export AWS_ACCESS_KEY_ID=...` /
`export AWS_SECRET_ACCESS_KEY=...` / `export AWS_DEFAULT_REGION=us-east-1` / `or configure ~/.aws/credentials and
optionally AWS_PROFILE.` Tag READ IN CODE (`providers/__init__.py:44-49`).
SAY: In the third, you start the voice client from the command line, and it tells you to set your AWS credentials first. As if you were not signed in at all.

SHOW: The three lines shrink into a column on the left; a YELLOW-bordered card on the right: "Signed in. Can see
their names. Can't read them. Your own app says you're not signed in. Whose building is this?" Then two GREY chips:
"Part 1 · the badge", "Part 2 · the doors".
SAY: Signed in. Able to see their names, unable to read them. And your own app says you are not signed in. Whose building is this? By the end of this episode you will be able to explain all three lines. You will also know every AWS service our project touches, which ones cost money right now, and which ones we never used.

---

## S02 · Two businesses, one building — `s02_building.py` · `FencedBuilding`

SHOW: V-E `FencedBuilding` builds: a wide ORANGE dashed rectangle, label "one AWS account · one bill · us-east-1". A
small map inset (GREY outline of the US east coast, "still true" badge from season 1 E0 S06) lights a dot
"us-east-1 · Northern Virginia". A WHITE card "IAM = the security desk's rulebook: who may do which action to which
thing". Course tag "AC215 L15, 01:10". Tag TEAM NOTES (`TEAM_SETUP.md:22`).
SAY: Start with three words. An AWS account is a walled building with one bill: everything inside is paid for together. A region is the city where the rooms are, and ours are in Northern Virginia, U S East one. And IAM, identity and access management, is the security desk's rulebook: who may do which action to which thing.

SHOW: The glass wall slides in (~40/60). Left, dimmed ORANGE: generic rooms "a production cluster", "a production
database", "a production load balancer", "a production bucket", "a production secret", each with a blurred
`careonex…` name plate; plaque "Nadir's business (careonex-*)". Right, lit and empty. A door at the front labelled
`AC215`; five WHITE badge glyphs queue (Caroline, Helen, Junyi, Marco, Nadir); Nadir's has a second gold-edged key
`AC215-Admin`. Ribbon: 09-29 "Identity Center on · AC215 set · four teammates" (M1). Tag TEAM NOTES
(`TEAM_SETUP.md:5`, `:24`, `as-built/README.md:15-16`).
SAY: Now the surprise. This building is not ours. It is Nadir's production account, and behind a glass wall run the rooms of the real CareOneX business. We are visitors. In September, Nadir switched on the reception desk and made one kind of visitor badge, called AC215, for the four teammates. He keeps a second, stronger key for himself.

SHOW: Two stamps: GREEN-underlined `ac215-*` on our side, blurred `careonex-*` on theirs. A pulse runs from the
`AC215` door only to the `ac215-*` stamp. Quote (`TEAM_SETUP.md:45-46`): "everything the course creates is named
ac215-*; every production resource is named careonex-* and never appears below".
SAY: What keeps visitors out of production is a naming rule. Everything the course creates is called ac215 dash something. Everything production owns is called CareOneX dash something. Our rulebook only ever names the first.

SHOW: Side note card (GREY): "Why not a separate account? 'Acceptable for a course team working on synthetic data'
— move if the team grows or real calls arrive" (`TEAM_SETUP.md:525`).
SAY: Why not a separate account? The team's notes call this acceptable for a course team working on synthetic data, and say to move if the team grows or real calls arrive.

SHOW: Quick check card: "A new bucket is called careonex-test. Can your badge touch it?" → at "No.": answer card "No:
the rulebook only names ac215-*, and silence means no."
SAY: Quick check: a new bucket is called CareOneX dash test. Can your badge touch it? No. The rulebook never names it, and silence means no.

---

## S03 · From face to badge — `s03_handshake.py` · `BadgeHandshake`

SHOW: The Part 1 journey tracker draws (10 stations). Station 1 lights: an envelope "invite · open it the same day;
the link expires". Station 2: GREY terminal types `aws configure sso`; prompts appear one by one (`SSO session name:
careonex`, `SSO start URL: <PORTAL_URL>`, `SSO region: us-east-1`, "the only account offered", "the only role
offered: AC215", `profile name: careonex-team`). A GREY card `~/.aws/config` fills with names only; stamp "no keys in
this file". Tag TEAM NOTES (`TEAM_SETUP.md:586-600`).
SAY: How does a person become a badge? Follow the ten stations on the strip at the top. Station one is an invitation e-mail: open it the same day, because the link expires. Station two is a command you run once, AWS configure SSO. It asks for a session name, the portal address and the region, then offers the only account and the only role you have, AC215, and saves a profile called careonex-team. Look at what it writes into your dot AWS folder: names and an address. No keys.

SHOW: Station 3: `aws sso login --profile careonex-team`; a browser tile (stamp ILLUSTRATION, no URL text):
password dots, then a phone glyph "MFA". Tag TEAM NOTES (`TEAM_SETUP.md:27`).
SAY: Station three is AWS SSO login. A browser opens, and you prove who you are with your password and a second factor on your phone. That is the only step where a person is checked.

SHOW: Station 4: a GREEN file drops into `~/.aws/sso/cache/` with a small lock and a small clock "sign-in session".
An ORANGE desk "IAM Identity Center" behind it.
SAY: Station four: the reception desk, called IAM Identity Center, remembers that sign-in as a token in a cache file on your disk, with a clock of its own.

SHOW: Station 5: a PINK arrow carries the token to an ORANGE desk "STS"; it returns a WHITE badge stamped `AC215`
with three BLANK slots "access key · secret · session token" and a big clock face "8 h".
SAY: Station five: whenever a tool needs to act, it carries that token to STS, the badge printer. STS prints temporary keys, an access key, a secret and a session token, stamped AC215 and good for eight hours.

SHOW: Station 6: `aws sts get-caller-identity` → the badge held up to a mirror; the redacted ARN with three
underlines: `<TEAM_ACCOUNT_ID>` "the building", `AWSReservedSSO_AC215_<…>` "the role your template became", `<you>`
"your session". PURPLE INFERRED tag on the role-name shape (capture A1).
SAY: Station six: get caller identity holds the badge up to a mirror. The answer is an address with three parts: the building, which is our account number, hidden here; a role whose name starts with AWS Reserved SSO, then AC215; and your session.

SHOW: A three-row "decoder" card (stays to the end of the scene): **permission set** `AC215` = the template Nadir
edits · **role** `AWSReservedSSO_AC215_…` = what the template becomes inside the account · **profile**
`careonex-team` = your laptop's nickname for "this account + this role".
SAY: Three words that sound alike are worth separating. The permission set, AC215, is the template Nadir edits in one place. The role is what that template becomes inside the account. The profile, careonex-team, is your laptop's nickname for this account plus this role.

SHOW: Contrast strip: left GREY "IAM user: permanent badge + key on disk forever" (course tag "AC215 L15, 02:33"),
crossed out; right WHITE "ours: SSO only · no IAM users · temporary keys · MFA · one place to revoke"
(`TEAM_SETUP.md:524`).
SAY: Notice what is missing. Nobody on the team has an IAM user, a permanent badge with a key that lives on disk forever, like the one in the course's lecture fifteen. That is a choice: temporary keys, a second factor, and one place to revoke.

---

## S04 · The 8-hour clock, and the gate on just up — `s04_clock.py` · `EightHours`

SHOW: A day strip 9:00 → 17:30. The WHITE badge (clock face) signs small PINK envelopes to an ORANGE "Bedrock" at
9:00, 11:00, 14:00. The clock hands sweep; the badge greys; at 17:30 the next envelope bounces back RED
`ExpiredToken`. Tracker: station 5 lit.
SAY: Now watch one day. You sign in at nine, and the badge signs every call you make: nine, eleven, two o'clock. At half past five, the next call bounces back: expired token.

SHOW: A second, smaller clock appears on the GREEN token file ("sign-in session") next to the big "8 h" clock on the
badge ("role keys"). PURPLE INFERRED tag "two clocks · AWS SSO behaviour; the sign-in length is an Identity Center
setting". A small loop arrow: token file → STS → fresh badge, while the small clock still runs.
SAY: There are really two clocks. The role keys on the badge last eight hours, but the command line quietly prints fresh ones while your sign-in is still alive. The second clock is the sign-in itself, the token in the cache, and when that one runs out, nothing can print new keys. That is our reading of how AWS sign-in works; how long the second clock runs is a setting only Nadir can see.

SHOW: `aws sso login --profile careonex-team` types; stations 3–5 replay quickly; a new WHITE badge. Then a card:
"Nadir cuts off a lost laptop or a leaver → their old keys die within 8 h" (`TEAM_SETUP.md:549`; the removal is what
stops new keys, the 8 h bounds the ones already printed).
SAY: The fix is the one you already know. AWS SSO login runs stations three to five again, and a new badge comes out. And the clock is a feature, not a nuisance: once Nadir cuts someone off, for a lost laptop or a teammate who leaves, the old badge stops working by itself within eight hours.

SHOW: Station 7 lights. `justfile:13-15` in a `code_panel()`:
`@aws sts get-caller-identity --profile "${AWS_PROFILE:-careonex-team}" > /dev/null || { echo "Sign in first: aws sso
login --profile careonex-team"; exit 1; }` then `docker compose up --build --wait retrieve web`. A grey badge walks
into `just up`: the first line prints "Sign in first: …" and a RED bar stops before the second line ("Docker never
starts"). Born-on chip in Conny's colour: "11-23 · Conny · justfile:14 (3fa3d40)". Tag READ IN CODE.
SAY: Station seven is a gate. Before just up starts anything, it asks STS whose badge this is. If there is no answer, it prints sign in first, with the exact login command, and stops before Docker builds a single container. Why check so early? Because a container that starts without a badge fails much later, deep inside a voice call, with a far less helpful message. That gate is one line in the justfile, and you wrote it on November twenty-third.

---

## S05 · The badge enters a container — `s05_mount.py` · `MountTunnel`

SHOW: Station 8 lights. Gloss card (~25 s) with a "see E6" chip: a BLUE box "container = a sealed box with its own
folders, started from an image"; a GREY page "Compose = the file that says which boxes just up starts and what each
one sees". Then a one-line card: "two kinds of profile: AWS profile (careonex-team) = which badge · Compose profile
(--profile pipeline) = which group of boxes".
SAY: Station eight. Our code does not run on your laptop directly; it runs in containers. A container is a sealed box with its own folders, started from an image, and Compose is the file that says which boxes just up starts and what each one sees. Episode six builds them. One warning about words: an AWS profile picks which badge, while a Compose profile picks which group of boxes.

SHOW: `MountTunnel`. Left a GREY laptop holding `~/.aws` (cards `config`, `sso/cache/…`); right a BLUE box
`retrieve` with an empty `/home/app/.aws`. The compose excerpt as a `code_panel()` (`docker-compose.yml:8-10`,
`:12-17`, `:19-22`); the line `- ${HOME}/.aws:/home/app/.aws` glows and becomes a PINK tunnel between the two. Three
YELLOW sticky notes land on the box: `AWS_PROFILE=careonex-team`, `AWS_DEFAULT_REGION=us-east-1`,
`AWS_SDK_LOAD_CONFIG=1`. Quote: "Nothing is baked into images." Tag READ IN CODE.
SAY: Your badge lives in your dot AWS folder on the laptop, and the box cannot see your laptop. So Compose opens a tunnel: that folder appears inside the box, and three sticky notes tell the AWS library which profile and which region to use. The file's own comment says it plainly: nothing is baked into images. If an image were pushed anywhere, no key would travel with it.

SHOW: Inside `retrieve`, a small ORANGE-outlined gear "botocore" climbs a ladder (PURPLE INFERRED, "botocore
documentation"): "keys in env?" ✗ → "profile in config (SSO)" ✓ → greyed "… shared credentials file …" → greyed "on
AWS: the container's role". At ✓ the gear reads the token card through the tunnel.
SAY: Inside retrieve, the AWS library for Python climbs a fixed ladder: keys in the environment first, then your profile, then other places, and on AWS, a role attached to the machine. It finds your SSO profile and reads the token through the tunnel.

SHOW: The YELLOW ponder card appears with the question; the tunnel pulses.
SAY: Now a question for you. Why is that tunnel two-way? Why may the box write into your folder, not only read it?

PONDER(8 s, "Why is ~/.aws mounted read-write,\nnot read-only?")

SHOW: Answer beat: the gear writes a refreshed token card; an arrow goes OUT through the tunnel into the laptop's
cache. The compose comment glows: "mounted read-write so botocore can refresh it". MEASURED chip "docker compose
config: plain bind, no read_only".
SAY: Because the library does not only read your cached sign-in, it rewrites it when it refreshes. With a read-only tunnel, retrieve could not refresh its keys.

SHOW: A second BLUE box `web` joins, its own tunnel. Inside it a lighter-BLUE LIBRARY box "Nova resolver" copies the
badge's three blank slots onto three sticky notes on its own wall (`AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`,
`AWS_SESSION_TOKEN`) once; a small eye icon looking at the tunnel closes. Code chip `credentials.py:71-83` "fills them
only if not already set" and `session.py:65` "once per session". PURPLE INFERRED "frozen keys: not yet tested past an
expiry".
SAY: Our second box, web, behaves differently. Inside it, the voice library copies the badge's three slots into environment variables the first time it runs. On every later call it finds them already set, and never looks through the tunnel again. That is our reading of the code; nobody has tested it past an expiry yet.

SHOW: The clock jumps to 17:31; the laptop's token card turns fresh GREEN. YELLOW ponder card.
SAY: So, at five thirty-one you log in again. Does the browser call work without restarting anything?

PONDER(8 s, "You log in again at 5:31.\nDoes the browser call work without restarting anything?")

SHOW: Answer beat: `retrieve`'s gear re-mints from the fresh card (GREEN ✓); `web`'s sticky notes stay grey, the next
voice envelope bounces RED. A card: "aws sso login → if a call still fails: just down && just up". PURPLE INFERRED.
SAY: The search part does: retrieve prints fresh keys from the refreshed cache. The voice part probably not, because web is still holding the morning's keys. Log in again, and if a call still fails, run just down, then just up.

---

## S06 · Three switches and a signed envelope — `s06_toggles.py` · `ThreeSwitches`

SHOW: The `MountTunnel` picture, small. Toggle 1 with an M4 stamp: `docker-compose.mock.yml` line `volumes: !reset []`
glows; the tunnel bricks up; a dashed ORANGE "FAKE Bedrock" appears inside. MEASURED chip "0 mounts for the app
(just demo: retrieve + web)". Born-on chip "11-23 · Conny · docker-compose.mock.yml:15,21 (e1c28af)". Beside it, a
GitHub-runner glyph (WHITE outline), also with no badge: "CI runs with no AWS credentials, by design".
SAY: Three switches change that tunnel. The first is mock mode. Just demo starts the same two boxes with an empty list of folders, so the tunnel is bricked up and a fake Bedrock answers inside. No badge, and no bill. You wrote that empty list too, on November twenty-third. And that is where Milestone four is graded: on a grader's laptop and on the CI runner, and neither has an AWS account.

SHOW: Toggle 2: a Windows glyph; `HOME` = blank; the tunnel's far end swings to `/.aws` (RED, empty). The PowerShell
line `$env:HOME = $HOME` with a "still true" badge (season 1 E0 S07). MEASURED chip "blank HOME → source: /.aws".
SAY: The second is Windows. The tunnel starts from your home folder, and if the home variable is blank, it points at an empty folder at the root of the disk. The one-line fix from season one is still true: set home to your home folder in PowerShell.

SHOW: Toggle 3: the laptop slides away; the BLUE box sits in an ORANGE cloud "ECS"; a WHITE hat drops onto it from
above: "no profile at all · the task role, E9" (`deploy/retrieve/README.md:38`). Tracker: station 10 lights.
SAY: The third is the cloud. On ECS there is no laptop and no profile at all. The container gets a badge of its own, a hat, and hats are part two.

SHOW: Back to the laptop. Station 9 lights. The YELLOW question "What is the income limit for MLTSS in New Jersey?"
flies from the page into `web`, over to `retrieve`; then, in order, PINK arrows light: ORANGE "STS: which account?" →
GREEN bucket `ac215-program-kb-<TEAM_ACCOUNT_ID>` → S3 `GetObject config/knowledge-base.json` → `<KB_ID>` → ORANGE
"Bedrock Retrieve". Second flight: only "Bedrock Retrieve" lights; small sticky notes "remembered (lru_cache)" sit on
the STS and S3 steps. Tag READ IN CODE (`src/retrieve/careonex_retrieve/config.py:27-45`).
SAY: Now follow the season's question through retrieve, signed by your badge. To find its library, retrieve first asks STS which account it is in, and builds the bucket name from that number. It reads a small config file from that bucket to learn the knowledge base's I D, and only then calls Bedrock's retrieve. Ask a second question, and only Bedrock lights up: the account and the I D are remembered for the life of the process.

SHOW: One PINK envelope opens (PURPLE INFERRED "header shape: AWS documentation"):
`POST https://bedrock-agent-runtime.us-east-1.amazonaws.com/…/retrieve` ·
`Authorization: AWS4-HMAC-SHA256 Credential=<key id>/…, Signature=<hex>` · `X-Amz-Security-Token: <blank slot>` ·
`X-Amz-Date: 20261130T…`. The secret-key slot stays behind in the box, glowing; only the signature travels. On arrival
an ORANGE desk: "recompute signature ✓ · check the clock ✓ · → the rulebook (next)".
SAY: Open one of those envelopes. It is an ordinary HTTPS post to a regional address. The secret key never travels: it stays in the box and computes a signature, which goes into a header with the key's I D, a timestamp and the session token. AWS recomputes the signature, checks the clock, and only then opens the rulebook.

---

## S07 · The voice quirk — `s07_quirk.py` · `TwoGates`

SHOW: `TwoGates`: two turnstiles in front of an ORANGE "Nova stream". Gate B (right, nearer the stream): three lanes
"env keys → ~/.aws/credentials → SSO profile" (`credentials.py:1-3`). Gate A (left, in front): a sign with
`_nova_preflight` in a `code_panel()` (`providers/__init__.py:40-44`: `has_env = …`, `has_file =
os.path.exists(os.path.expanduser("~/.aws/credentials"))`). Tag READ IN CODE.
SAY: Back to the hook's third line. In front of the Nova stream stand two gates. Gate B is our resolver: it tries keys in the environment, then a credentials file, then your SSO profile. Your badge would pass its third lane.

SHOW: An SSO-only WHITE badge walks up to Gate A and is turned back; the five-line message flashes RED.
SAY: But gate A, the preflight, stands in front of it, and it only looks for keys in the environment or a file called credentials in your dot AWS folder. SSO never creates that file, so gate A turns you away with that five-line message.

SHOW: `touch ~/.aws/credentials` types; an EMPTY GREEN file appears, "0 bytes". Gate A opens (✓ "the file exists").
At Gate B the badge skips lane 2 ("no section for your profile", `credentials.py:20-27`) and passes lane 3.
(`TEAM_SETUP.md:618`.)
SAY: The team's fix is to touch that file, which creates it empty. Gate A sees that the file exists and opens. Gate B finds nothing inside, skips it, and still uses your SSO lane.

SHOW: A third PINK path from the browser page goes around Gate A; `src/web/server.py:201-203` highlighted: "The CLI's
Nova credential-file preflight is not used here, because it rejects valid AWS SSO profiles…". Two RED dots on the
gate: `cli.py:82`, `smoke.py:161`. Born-on chip "10-18 · Conny · moved the check into the provider registry
(f830a56) · it dates from the first commit". Errata chip (on screen only): "label says 'Nova 2 Sonic'; default is
2.5".
SAY: The browser page never meets gate A. The web bridge skips the preflight on purpose, because it rejects valid SSO profiles, so only the command-line client and just smoke trip on it. The check dates from the very first commit, and in October you moved it into the provider registry. It is a usability bug, with a one-line fix waiting.

SHOW: Quick check card "Does the browser page need the empty credentials file?" → at "No.": "No: the web bridge never
calls the preflight."
SAY: Quick check: does the browser page need the empty file? No. The web bridge never calls the preflight.

---

## S08 · The rulebook — `s08_rulebook.py` · `PolicyEvaluator`

SHOW: The permission-set JSON as a tall scroll with 31 `Sid` tabs down the side. Zoom to `CourseBuckets`
(`ac215-permission-set.json:61-88`) in a `code_panel()`: `"Effect": "Allow"`, `"Action": ["s3:CreateBucket", …,
"s3:DeleteObject"]` (18 actions, shortened), `"Resource": ["arn:aws:s3:::ac215-*", "arn:aws:s3:::ac215-*/*"]`. Brackets
label "who: whoever wears AC215 (implicit)", "can do what: actions", "to which things: resources". Course tag "AC215
L10, 13:19". Tag READ IN CODE.
SAY: Every call your badge signs is checked against one rulebook, the policy inside the AC215 permission set. It is a list of thirty-one sentences, called statements. Here is one, course buckets: allow these eighteen S3 actions, from creating a bucket to deleting an object, on every bucket whose name starts with ac215 dash, and on everything inside it. Who? Whoever wears the badge. Doing what? The actions. To which things? The resources.

SHOW: One-sentence card: "an ARN is a postal address: service · region · account · thing", with
`arn:aws:s3:::ac215-*` under it and two empty slots circled. Quick check card q1: "Our bucket ARN has no region and no
account. How does AWS know whose bucket it is?" → at "S3 bucket names": answer card.
SAY: Each resource is written as an ARN, a postal address: service, region, account, thing. Quick check: our bucket address has no region and no account in it. So how does AWS know whose bucket it is? S3 bucket names are global across all of AWS, so the name alone must be unique. That is why ours ends in the account number, and why we never show it.

SHOW: `SageMakerInstanceGuard` (`:189-215`) in a `code_panel()`: RED `"Deny"`, the 7 create actions (shortened),
`"Resource": "*"`, the `Condition` `ForAnyValue:StringNotLike` on `sagemaker:InstanceTypes` with the 7 allowed types
(shortened). A GOLD "money guard" chip.
SAY: Now a Deny, the SageMaker instance guard. It denies the seven actions that create SageMaker jobs, on anything, if any requested machine type is not on a list of seven. It is not about production at all. It is a money guard: no renting a giant GPU machine, even under our own names.

SHOW: `PolicyEvaluator`: a three-stage machine "1 any Deny matches? → RED stop · 2 any Allow matches? → WHITE ✓ ·
3 otherwise → grey 'no rule = no (implicit deny)'". Run 1: card `s3:PutObject · ac215-program-kb-<…>/chunks/x.json` →
stage 2 ✓ via `CourseBuckets`. Run 2: `sagemaker:CreateTrainingJob · ac215-big · ml.p4d.24xlarge` → stage 2 would
match `CourseSageMaker`, but stage 1 catches `SageMakerInstanceGuard` → RED `explicitDeny`.
SAY: AWS reads the rulebook the same way for every request. First, does any Deny match? Then the answer is no, whatever else says yes. Next, does any Allow match? Then yes. Otherwise, no. Run one writes a chunk into our bucket: no Deny, and course buckets allows it, so yes. Run two starts a training job on a huge GPU machine: an Allow matches, but the guard's Deny catches it first, so it is an explicit deny.

SHOW: Quick check card q3: "s3:GetObject on an object in a production bucket (blurred careonex… stub): Deny, Allow,
or neither?" → at "Neither.": run 3 animates: no Deny matches, no Allow matches → grey `implicitDeny`.
SAY: Quick check: reading an object from a production bucket. Deny, Allow, or neither? Neither. No statement mentions it, so the answer is an implicit deny. That silence is what protects production.

SHOW: Counter at the side (no fill bar): "31 rules · 2 Deny · 4 with conditions · ≈ 8,980 / 10,240 characters as
applied". Tag MEASURED; GREY note "team's figure 'about 9,000': right". PURPLE INFERRED chip "about one more widening
fits · M5: ask early".
SAY: One number to remember. The rulebook may hold ten thousand two hundred and forty characters, and ours uses about nine thousand, close to ninety percent. There is room for about one more widening, so if Milestone five needs a new door, ask Nadir early.

---

## S09 · The staircase, the declined shortcut, and the proof — `s09_staircase.py` · `PermissionStaircase`

SHOW: `PermissionStaircase`: five dated steps on the ribbon, each adding rooms to the right side of a small V-E:
09-29 (M1) "Nova Sonic only" → 10-03 (M2) "+ S3, S3 Vectors, KB, Titan" → 10-20 (M2) "+ benchmark models, model
listing, Polly" (`29cd412`) → 11-04 (M3) "+ SageMaker, ECR, Service Quotas, SageMaker budget" (`e8863d1`) → 11-11
(M3) "+ ECS, logs, alarms, dashboards, secrets, SNS, schedules, describes · 2 Deny guard rails" (`8f742a8`). GREY
note "first two steps predate git: TEAM NOTES". Milestone stamps on every step.
SAY: The rulebook did not arrive at once. It grew like a staircase, one step for each thing the team needed. September twenty-ninth, Milestone one: the badge and one door, the voice. October third, Milestone two: the library, with S3, the vector store, the knowledge base and Titan. October twentieth: more models, to compare. November fourth, Milestone three: training on SageMaker, and a shelf for images. November eleventh: a deployment, with its logs, alarms, dashboards and a secret, plus the two money guards.

SHOW: Beside the stairs, a ghost staircase in dashed GREY: "Option A: four FullAccess policies" (`as-built/README.md:4-8`).
YELLOW ponder card.
SAY: At that last step the team first asked for the easy version: four of AWS's ready-made full access policies. Nadir said no. Think about why.

PONDER(8 s, "FullAccess would have been easier.\nWhat could a teammate have broken?")

SHOW: Answer beat: each FullAccess block, applied, dissolves the glass wall; five RED consequence cards fly to
production's rooms: "delete the production stacks", "run your own container as the production API", "read every
production log", "change security groups, delete load balancers", "delete or replace production images". Quote: "The
managed policies erase it; the inline policy keeps it." Tag TEAM NOTES (`as-built/README.md:17-31`).
SAY: Full access means everything for that service, everywhere in the account, and the account includes production. A teammate could have deleted production's stacks, run their own container as the production API, read every production log, changed its network, or replaced its images. The naming rule is the fence, and full access erases it.

SHOW: A scoreboard: "51 simulated · 24 allowed ✓ · 27 refused ✓ · 0 surprises", then the 27 split "25 implicit (no
rule) · 2 explicit (the guards)" (MEASURED), and "live AccessDenied on 5 production resources" (TEAM NOTES). Then two
terminal lines: `create-experiment ac215-smoke` ✓ / `create-experiment careonex-smoke` ✗ `AccessDeniedException`
(GREY subtitle "an Experiment = an empty named folder in SageMaker; the cheapest possible write";
`sagemaker-smoke-2026-11-04.md:12-17`). Errata chip (GREY, on screen only): "two SageMaker fences: the account allows
7 types and 4 h; our launcher stops at 2 types and 2 h (launch.py:59-60) · see E7".
SAY: Then the proof that the narrow version works. Nadir asked the policy simulator fifty-one test questions: twenty-four should be allowed and twenty-seven refused, and every answer came back as expected. Of the twenty-seven refusals, twenty-five are silence, and only two are the money guards. Live checks on five production resources were refused too. The shortest proof is two lines: create an empty SageMaker experiment called ac215 smoke, and it works; call it CareOneX smoke, and access is denied.

SHOW: Hat pegs light on their own steps: one on 10-03 (KB role), one on 11-04 (SageMaker role), four on 11-11. End
frame card (YELLOW border): "By 11-11 there are six hats. Who wears a hat, if not you?"
SAY: Along the way, three of those steps added something else: hats. One on October third, one on November fourth, and four on November eleventh. By November eleventh there are six hats. Who wears a hat, if not you?

---

## S10 · Hats for machines — `s10_hats.py` · `HatRack`

SHOW: Part 2 title card "Part 2 · The doors". The tracker switches to `people · data · models · compute · operations`.
The WHITE badge flips over and is a hat; brim tag "may be worn by: people who passed SSO + MFA".
SAY: Part two: the doors. Start with a confession about your badge. It is a hat too: a role, worn for a while, and its tag says who may wear it, people who passed SSO and a second factor.

SHOW: A hat rack with six WHITE hats labelled `AC215-KnowledgeBaseRole`, `AC215-SageMakerExecutionRole`,
`AC215-EcsTaskExecutionRole`, `AC215-EcsTaskRole`, `AC215-EcsInfrastructureRoleForExpress`, `AC215-SchedulerRole`.
`AC215-KnowledgeBaseRole` flips: brim "may be worn by: bedrock.amazonaws.com, only from this account" (trust policy);
crown "list/read the knowledge bucket · s3vectors:* on ac215-* · invoke Titan v2" (permission policy). Course tag
"AC215 L14, 15:13". Tag TEAM NOTES (`TEAM_SETUP.md:483-498`).
SAY: A role is a hat with permissions. Nobody owns it; whoever is allowed puts it on, and STS prints the same three-slot card for a machine as it does for you. Every hat carries two tags. Inside the brim, who may wear it: the trust policy. On the crown, what it lets the wearer do: the permission policy. Take the knowledge base hat. Its brim says only Bedrock, and only for our account. Its crown says read the knowledge bucket, use the vector store, and call Titan.

SHOW: Hats drop onto machines: KB role → an ORANGE "Bedrock ingestion" robot (M2, 10-03); SageMaker role → a training
bench (M3, 11-04); SchedulerRole → an alarm clock (dotted: "may only start ac215-* pipelines · no schedule ever set").
SAY: A person proves who they are with a password and a phone. A training job has no face, so its hat names the AWS service that may wear it. The knowledge base hat went to Bedrock's ingestion in October. The SageMaker hat went to the training bench on November fourth. The scheduler hat may only start ac215 pipelines, but nobody ever set that clock.

SHOW: The three ECS hats hang together under one grouped card: "three hats for one container in the cloud — opened in
E9". A small GREY side card: "service-linked roles: hats AWS makes for itself (auto scaling, ECS, load balancer)".
SAY: The last three belong to one container in the cloud, and episode nine opens them. AWS also makes hats for itself, called service-linked roles. But all six of ours were made by Nadir, each for exactly one kind of machine.

SHOW: Quick check card "Who may wear AC215-KnowledgeBaseRole, and who may not?" → at "Only Bedrock": "Only Bedrock,
only for our account. Not you, not a container."
SAY: Quick check: who may wear the knowledge base hat, and who may not? Only Bedrock, and only for our account. Not you, and not a container.

---

## S11 · Handing a hat: PassRole and the confused deputy — `s11_passrole.py` · `PassRole`

SHOW: Your WHITE badge holds a hat out toward an ORANGE service. `PassTeamRoles` in a `code_panel()`
(`ac215-permission-set.json:133-149`): `"Action": "iam:PassRole"`, `"Resource": "arn:aws:iam::<TEAM_ACCOUNT_ID>:role/AC215-*"`,
`"Condition": {"StringEquals": {"iam:PassedToService": [5 services]}}` (shortened). Tag READ IN CODE.
SAY: You cannot wear a machine's hat, and you cannot edit one. But you can hand one to a machine, and that is called pass role. It is powerful: hand a strong hat to a machine you control, and you have borrowed its powers. So our rule names both sides: which hats, only those named ac215 dash something, and to which services, a list of five.

SHOW: Three runs: hand `AC215-EcsTaskRole` to `ecs-tasks` ✓ (chip "live: ac215-permcheck:1 registered"); hand it to an
ORANGE "Lambda" glyph → the hat bounces RED `implicitDeny` ("Lambda is not in the list"); hand a blurred production
task hat to ECS → RED `implicitDeny`. Tag TEAM NOTES (`policy-simulation-2026-11-11.md:16-18`, `:48-49`, `:79`).
SAY: Hand the ECS task hat to ECS: allowed, and the team proved it live by registering a test task. Hand the same hat to Lambda: refused, because Lambda is not on the list. Hand a production task hat to ECS: refused, because its name is not ours.

SHOW: Confused-deputy beat: a second, distant dashed rectangle "someone else's account"; an ORANGE ECS robot from it
reaches for our hat. The hat's trust `Condition` card (`as-built/roles/AC215-EcsTaskRole.trust.json`):
`aws:SourceAccount = <TEAM_ACCOUNT_ID>`, `aws:SourceArn like arn:aws:ecs:us-east-1:<TEAM_ACCOUNT_ID>:*` snaps shut; the
robot's hand bounces. Then the SageMaker hat's brim: only `aws:SourceArn` like
`arn:aws:sagemaker:us-east-1:<TEAM_ACCOUNT_ID>:training-job/*`, the account segment underlined YELLOW. PURPLE INFERRED
tag "applied as in the proposal doc (capture E5-d)".
SAY: The trust side has its own lock. AWS services are shared by every customer, so a trust policy that only said ECS could let another customer's ECS borrow our hat. That trick has a name: the confused deputy. So our hats also name our account, either directly, as the source account, or inside the address of the job allowed to wear the hat. The SageMaker hat does it the second way.

SHOW: YELLOW ponder card.
SAY: Our hats say ECS, and also only for our account. Why is ECS alone not enough?

PONDER(8 s, "Our hats say 'ECS' and 'only for our account'.\nWhy isn't 'ECS' enough?")

SHOW: Answer card: "ECS serves every AWS customer. The account condition stops another customer's job from borrowing
our hat: the confused deputy."
SAY: Because ECS serves every AWS customer. The account condition stops another customer's job from borrowing our hat.

---

## S12 · The atlas I: people and data — `s12_atlas_people_data.py` · `AtlasPeopleData`

SHOW: V-S `ServiceAtlas` frame: five empty column headers `people · data · models · compute · operations` and a grey
shelf "never used" below. A GOLD legend: coin slot "per call", stopwatch "per second while running", taxi meter "per
hour while it exists", shelf "shelf rent per GB-month". Card styles legend: solid = used and billing · outline = used
and free · dotted = allowed but unused · flask EVAL = evaluation only · grey = never used.
SAY: Now the map of every door: the service atlas. It has five columns, people, data, models, compute and operations, and a grey shelf below for things we never used. Money runs on four meters: a coin slot that charges per call, a stopwatch that charges while something runs, a taxi meter that charges every hour something exists, and shelf rent for storage.

SHOW: The trace: the YELLOW question flies across the empty grid and lights only Nova Sonic, Titan, the KB, S3
Vectors, STS and S3 (cards land faintly in their columns), caption "every call", then dims them back.
SAY: First, one spoken question lights only the doors it uses on every call: Nova Sonic, Titan, the knowledge base, the vector store, STS, and S3.

SHOW: **People** column flies in (outline cards, M1 stamps): IAM Identity Center "the reception desk", IAM "the
rulebook", STS "the badge printer"; Access Analyzer + policy simulator (outline, M3 11-11) "the policy checker".
PURPLE INFERRED chip "free: AWS pricing".
SAY: The people doors are free: the reception desk, the rulebook, the badge printer, and the policy checker Nadir used for his fifty-one tests.

SHOW: **Data** column (solid, GOLD shelf-rent icons): S3 `ac215-program-kb-<TEAM_ACCOUNT_ID>` (M2; small prefixes
`raw/ text/ chunks/ config/ dvc/ reranker/`; "versioned"), S3 `ac215-ml-<TEAM_ACCOUNT_ID>` (M3, "SageMaker output"),
S3 Vectors `ac215-program-vectors-<TEAM_ACCOUNT_ID>` index `program-kb` (M2, "cents/month vs ~$175/month OpenSearch"),
Bedrock Knowledge Base `ac215-program-kb` (M2, coin slot "per query"), ECR `ac215-retrieve`, `ac215-train-smoke` (M3,
"a private shelf for our Docker images (E8) · ≈ $0.05/month for the 547 MB image"). Each card's one-liner appears as it
lands.
SAY: The data doors cost a little every month just by existing, because storage is rented by the gigabyte-month. The knowledge bucket holds the library's shelves, its snapshots and the reranker's data, with versioning, so old copies stay. A second bucket holds SageMaker's output. The vector store is the shelf the knowledge base searches, chosen because it costs cents a month instead of about a hundred and seventy-five dollars. The knowledge base itself charges when asked, not when idle. And ECR is a private shelf for our Docker images, about five cents a month for the retrieve image.

SHOW: A small GREY callback chip "the KB, from the inside: season 1 E2".
SAY: You know what the knowledge base does from season one. Here, it is just a door.

---

## S13 · The atlas II: models — `s13_atlas_models.py` · `AtlasModels`

SHOW: **Models** column, band 1 "used" (solid, coin slot): Nova 2.5 Sonic `amazon.nova-2-5-sonic` ("per second of a
call, silence included", M2 10-20) with a small ghost card "Nova 2 Sonic, the M1 default, one env var away"; Titan
Text Embeddings V2 (M2 10-03, "embeds chunks and questions"). Tag READ IN CODE (`nova_sonic/config.py:6-8`,
`careonex_kb/config.py:16`). A RED-edged then-vs-now strip under the ghost card (on screen only, trimmed from
narration per the brief): "season 1: Nova 2 Sonic → now: Nova 2.5 Sonic (validation run 14: 45/50 vs 42/50)".
SAY: Bedrock is a menu of hosted models you call by name. You pay per use, and nothing while idle. Two models carry the product. Nova two point five Sonic hears and speaks, and its older sibling, Nova two Sonic, is one setting away. Titan text embeddings turns text into vectors, for the chunks and for every question.

SHOW: Band 2 "evaluation only" (flask tag EVAL): Nova Pro "answer generator", Nova 2 Lite "judge", Cohere Rerank 3.5
"comparison", Nova Lite "eval scripts + retrieve's optional intent mode, off by default" (`retriever.py:445-452`,
`docker-compose.yml:146`).
SAY: A second band was let in on October twentieth so the team could compare. Nova Pro writes answers and Nova two Lite judges them, in the offline evaluation. Cohere Rerank competes with our own reranker. And Nova Lite plans extra searches in one optional search mode of retrieve, which is off by default.

SHOW: A one-line card beside band 2: "`us.` in `us.amazon.nova-2-lite-v1:0` = a cross-region inference profile: AWS may
serve the call from any US region; billing and the rulebook still go through our account". PURPLE INFERRED.
SAY: Some of these model names start with U S dot. That marks a cross-region profile: AWS may serve the call from any U S region, but the bill and the rulebook still go through our account.

SHOW: Band 3 "allowed but unused" (dotted): Nova Micro, Nova Multimodal Embeddings, Cohere Embed v4, Voxtral Mini /
Small, Claude Sonnet / Haiku 5.5 (small padlock "AWS hadn't enabled them for the account on 10-20"), Polly. MEASURED
chip "found only in IAM documents, never in app or eval code".
SAY: The third band is allowed but never called: Nova Micro, two embedding models, Voxtral, Polly, and two Claude models that AWS had not even enabled for the account in October. They appear only in the permission documents, never in our code. An allowed door you never open costs nothing.

SHOW: Quick check card "Which model bills even while nobody speaks?" → at "Nova Sonic.": "Nova Sonic: the mic streams
the whole session, silence included. Close the call." (`TEAM_SETUP.md:659-669`).
SAY: Quick check: which model bills even while nobody speaks? Nova Sonic. The microphone streams the whole session, so silence is billed as input too. Close the call when you are done.

---

## S14 · The atlas III: compute, operations, and the shelf we never used — `s14_atlas_rest.py` · `AtlasComputeOps`

SHOW: **Compute** column: SageMaker training jobs (solid, stopwatch, M3 11-04, "a rented GPU, by the second · graded
job ≈ $0.07"); SageMaker Pipelines `ac215-reranker-pipeline` (outline, M3 11-11, "the definition is free"). Tag TEAM
NOTES (`docs/milestone3/training-run.md:13-19`).
SAY: Compute is where money moves fastest. A SageMaker training job rents a GPU by the second and hands it back, and the graded run cost about seven cents. The pipeline that strings the steps together is only a definition, and that is free.

SHOW: ECS Express `ac215-retrieve` on cluster `default` + Fargate task "4 vCPU / 8 GB, a rented computer that runs one
container (E8)" + load balancer "the receptionist (E9)" + public IPv4 (solid, then dashed, RED stamp "deleted 11-26";
taxi meter "≈ $5.6–6.1/day while it existed"). Default VPC + security groups "the building's private street and its
door lists (E9)" and Application Auto Scaling pinned 1–1 (outline, free). Tag TEAM NOTES (`deploy/retrieve/README.md:57-73`,
`docs/milestone4/design.md:245-249`).
SAY: The Milestone three deployment was different. It rented a computer, a receptionist called a load balancer and a public address, all by the hour, used or not: about six dollars a day. So it was switched off on November twenty-sixth, after grading. The private street, its door lists and the autoscaler pinned at one were free.

SHOW: **Operations** column: CloudWatch Logs (coin), metrics via EMF (outline, "nothing publishes now"), dashboard
`AC215-CareOneX` (outline, "first 3 free"), 3 alarms `ac215-retrieve-*` (coin, PURPLE INFERRED "still there?"), SNS
`ac215-alerts` (outline), Secrets Manager `ac215/retrieve-api-key` (coin, "$0.40/month"), Budgets
`AC215-Bedrock-Monthly` $30 and `AC215-SageMaker-Monthly` $40 (outline, "alerts the owner, stops nothing"), Service
Quotas (outline), EventBridge Scheduler (dotted, "a hat, no schedule").
SAY: Operations is the building's diary, alarms and locks: logs, three alarms, a dashboard, an alert topic, the secret that holds our API key at about forty cents a month, and two budgets, thirty dollars for Bedrock and forty for SageMaker. A budget is a smoke alarm. It e-mails Nadir, and it stops nothing.

SHOW: The **grey shelf** fills (grey cards, one word each): EKS / Kubernetes "ECS played this part (E8)", Lambda, App
Runner "closed to new customers", CloudFormation "production's tool, not ours", Step Functions, SageMaker Model
Registry "an S3 approved/ folder instead", SageMaker endpoints / Studio / managed MLflow, X-Ray, Cost Explorer "owner
only". MEASURED chip "kubernetes · kubectl · create-schedule: 0 files".
SAY: And the grey shelf: things you might have expected, which we never used. There is no Kubernetes anywhere; ECS played that part, in Milestone three only. No Lambda, no App Runner, no Step Functions. CloudFormation is how production is built, not us. There is no model registry and no SageMaker endpoint. And Cost Explorer, the itemised bill, opens for the owner only.

SHOW: The whole atlas zooms out; the meters that still run pulse softly. YELLOW ponder card.
SAY: Look at the whole atlas once more. Nobody is using anything right now. Which meters are still running?

PONDER(8 s, "Which meters are still running,\nwith nobody using anything?")

SHOW: Answer beat: only shelf-rent icons keep pulsing (ECR, the secret, logs, two S3 buckets, S3 Vectors) plus the
three alarms with a PURPLE "?"; coin slots, stopwatch and the deleted taxi meter go still. Card "≈ $1–2/month ·
INFERRED · E10 does the bill".
SAY: Only shelf rent, plus maybe three alarms: the images, the secret, the logs, two buckets and the vector store. No coin drops without a call, no stopwatch runs without a job, and the taxi meter stopped on November twenty-sixth. Our estimate is one or two dollars a month, and episode ten does the bill.

---

## S15 · What you can and can't see — `s15_glass.py` · `GlassWall`

SHOW: `GlassWall`: a two-column table builds row by row in front of the glass. Left "you can list (names)": log
groups, load balancers, ECS services and clusters, ECR repository names, metric values — each row with its tiny
`Resource: "*"` citation (`:362`, `:292`, `:278`, `:241`, `:301`). Right "you cannot read (contents)": production log
lines, a production secret, a production bucket, a production database, the production stack (generic labels only).
Tag READ IN CODE; TEAM NOTES (`TEAM_SETUP.md:474-476`).
SAY: Back to the hook's second line. IAM can only fence what it can name, and some list everything actions cannot be limited to a prefix. Listing log groups, load balancers, ECS services, image shelves and metrics works across the whole account. So through the glass you see production's names, but never their contents: its log lines, its secret, its bucket or its database.

SHOW: Inverse surprise row: two things you cannot list, `ListSecrets` and SNS `ListTopics`, RED ✗, "their names alone
would leak production" (`as-built/README.md:62-63`).
SAY: Two lists were withheld on purpose: all secrets, and all alert topics. Their names alone would say too much about production.

SHOW: The bill row: "your two budgets ✓ · Cost Explorer ✗ · the $200 budget: probably ✗ (A3)", PURPLE INFERRED on
the last item.
SAY: Your view of money ends at two course budgets. Cost Explorer is closed to you, and the account's overall budget is probably closed too.

SHOW: The secret locker: `aws secretsmanager describe-secret --secret-id ac215/retrieve-api-key --query
'{name:Name,created:CreatedDate}'` → a WHITE card "name · created date" (no value). Then `get-secret-value`: the
padlock would open (`CourseSecrets` `secretsmanager:*` on `secret:ac215/*`, `:372-375`), but a hand stops; three RED
ghosts "terminal · scrollback · screen recording". The runbook's safe form: `export CAREONEX_API_KEY=$(aws … --query
SecretString --output text)` "prints nothing" (`deploy/retrieve/README.md:409-413`).
SAY: Now the strongest door your badge opens. Describe secret, on the secret that holds our API key, returns a name and a date, and nothing more. Get secret value would open the padlock, because the rulebook allows it on every ac215 secret. The team rule is never to let a value print, because it would land in your terminal, its history and any screen recording. The runbook captures it straight into a variable, so nothing is printed.

SHOW: Quick check card "Your badge may read ac215/* secret values. Why don't we?" → at "Because the value": "It would
print. Capture it in $(…) or don't run it."
SAY: Quick check: your badge may read those secret values, so why don't we, plainly? Because the value would print. Capture it in a variable, or don't run it.

SHOW: Last beat: `ac215-program-kb-<TEAM_ACCOUNT_ID>` large, the placeholder blurred over; caption "a bucket name is an
account id in disguise" (`AGENTS.md:26-30`).
SAY: Last, why do we blur a harmless-looking bucket name? S3 names are global, so ours carries the account number, and that number is the one thing this public video never shows. A bucket name is an account number in disguise.

---

## S16 · Recap and test yourself — `s16_recap.py` · `RecapBadge`

SHOW: The Part 1 tracker lights station by station while five thumbnails (handshake, tunnel, evaluator, hat rack,
atlas) shrink onto the fenced building. Caption "one building · one badge · one rulebook · six hats · five shelves".
SAY: One building, one badge, one rulebook, six hats, and five shelves of doors.

SHOW: The calendar ribbon replays the staircase: M1 09-29 → M2 10-03, 10-20 → M3 11-04, 11-11, then the RED "deleted
11-26" stamp, then M4 "no new AWS".
SAY: The badge and its first door came in Milestone one, the library doors in Milestone two, and compute and operations in Milestone three. Milestone four added no AWS at all.

SHOW: The three hook lines return, each with a one-line answer beside it: "signed in → an 8-hour SSO badge" ·
"see names → some lists can't be fenced by name" · "can't read → no rule says yes" · "app says not signed in → a check
stricter than the lock".
SAY: Now the three lines from the start. You were signed in, because SSO gave you an eight-hour badge. You could see production's names, because some lists cannot be fenced by name. You could not read them, because no rule says yes, and silence means no. And the voice client complained because its preflight is stricter than the lock it guards.

SHOW: Three places code runs, three panels: "your laptop · badge through the tunnel" · "the M3 cloud · a hat · deleted
11-26" · "a grader's laptop / CI runner · no badge · mock mode" (the third glows; M4 stamp).
SAY: Our code runs in three places. On your laptop, with your badge through the tunnel. In the Milestone three cloud, under a hat, deleted on November twenty-sixth. And on a grader's laptop or a CI runner, with no badge at all, in mock mode. Milestone four is graded entirely in the third place.

SHOW: Quick check card "Which of these did Milestone 4 add to AWS: a role, a bucket, a service, nothing?" → at
"Nothing.": "Nothing. It deleted the one thing that billed by the hour."
SAY: Quick check: what did Milestone four add to AWS, a role, a bucket, a service, or nothing? Nothing. It deleted the one thing that billed by the hour.

SHOW: "Test yourself" card (7 questions, BRIEF "Recap"; answers in `exercises.md`), then next-episode chips: E6 (the
line of code), E7 (the SageMaker hat at work), E8–E9 (the ECS hats), E10 (the coins).
SAY: Pause here and try the seven questions on the card. Next, episode six follows one line of code into a container, episode seven puts the SageMaker hat to work, episodes eight and nine open the ECS hats, and episode ten counts the coins.
