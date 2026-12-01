# CareOneX S2 E1 · One program, three addresses: why does localhost:8080 work on your Mac and fail inside web?

## 00:00 — Three addresses, one request
Here is one small letter, the question this whole season follows. What is the income limit for MLTSS in New Jersey? Send me the top five passages.
From a terminal on your Mac, it goes to localhost, port eighty-eighty, slash retrieve. The retrieve program answers.
From inside the web container, the voice agent sends the very same letter to a different address: retrieve, port eighty-eighty. The same program answers.
And in Milestone 3, from the same terminal, the deploy guide sent it to an https address in the cloud, with a key in a header. Again retrieve answered, but a different running copy of it, on Amazon's machines. That service was deleted on November twenty-sixth, so its address here is a placeholder.
Now the strange one. Send the first address, localhost port eighty-eighty, from inside web. Connection refused. Same words, same program, and nobody answers.
Same body, same program. Three addresses work, and one fails. Why? By the end of this episode you will name every hop on all four lines.
To get there, we need five words: process, port, request, name and connection. And two guards: fences, and a seal. This is the dictionary episode, and later episodes use these words without explaining them again. Everything you see today runs on a laptop in mock mode, with no AWS and no cost.

## 01:27 — A program is a process
Word one: process. A program on disk is a recipe. A process is that recipe being cooked, right now. The operating system gives each process a number, its P I D, like a ticket.
Retrieve's recipe is one command: careonex retrieve serve. In its container it is the first process, so its number should be one. It starts uvicorn, the web server that holds the door and speaks HTTP. Inside uvicorn sits FastAPI, which turns our Python functions into routes, like slash health and slash retrieve.
Here is a bare run on a laptop, without Docker, in mock mode. It prints its process number, says the key check is off, says lookups come from the mock file, and ends with: Uvicorn running on zero dot zero dot zero dot zero, port eighty-eighty. To serve means to sit by that door and wait for knocks, forever.
Notice what start-up does not do: it makes no AWS call. The Bedrock client is created only on the first lookup, and slash health never touches AWS. That is why a health check can knock every five seconds for free.
The web container has its own process, python server dot py, the bridge, behind door eighty-seven sixty-five.
One recipe can be cooked in two kitchens at once. The retrieve on your laptop and the retrieve that ran in the cloud in Milestone 3 were the same program, but two different processes. That is the third address from the opening.
Quick check: if retrieve's process stops, what happens to door eighty-eighty? It goes dark. No process, no door.

## 03:07 — Ports are numbered doors
Word two: port. An IP address finds a machine, the way a street address finds a building. A port picks one door on it. There are about sixty-five thousand numbered doors, and behind each open one stands exactly one listening process.
We use three. Eighty-eighty is retrieve. Eighty-seven sixty-five is the bridge in web, which also serves the page. And four forty-three, on the cloud side, is the standard door for HTTPS.
In Milestone 3, none of our code stood at door four forty-three. A receptionist did: the load balancer. It took each letter and forwarded it to retrieve's door eighty-eighty. Episode nine shows it in detail.
Quick check: why did the cloud address have no four forty-three in it? Because it is the default door for HTTPS, so curl and browsers fill it in for you.
Season one called a port a numbered door, and that is still true. It also explains a common error. Start a second program on eighty-eighty while retrieve holds it, and Docker says: port is already allocated. One door, one listener.
The fifth word lives between two doors, so it belongs here too. Before any letter moves, the two sides open a connection: a phone call between two doors, called TCP. HTTP letters travel on that call. A request can ask to hang up after one reply, and a WebSocket, later, is a call that stays open.

## 04:34 — Loopback vs every interface
Zoom into one machine. Each of its network cards is a wall with its own address. The inner wall is loopback: one two seven dot zero dot zero dot one, also called localhost. Only programs on this same machine can reach a door in that wall. The outer wall is the Wi-Fi card, with the address the network gave you.
When a server starts, it chooses which walls get its door. Listening on loopback puts the door in the inner wall only. Listening on zero dot zero dot zero dot zero means: put my door in every wall I have.
A container gets its own network room inside the laptop, with its own walls: its own loopback and its own network card. It is not a separate computer; episode six shows what it shares. Uvicorn listens on all interfaces inside the container, and it must. Docker's porter arrives at the container's network card, not at its loopback, so a loopback-only door would be out of its reach.
Here is the porter at work. Your curl calls the laptop's door eighty-eighty. The porter picks up, opens a second connection to the container's door eighty-eighty, and moves the bytes across, without opening the envelope. Docker moves bytes; it does not read HTTP.
The publish rule in the Compose file decides which laptop wall gets that door. Read it in three parts. First, one two seven dot zero dot zero dot one: the laptop's loopback wall. Then eighty-eighty, the laptop's door. Then eighty-eighty again, the container's door.
In Milestone 2, retrieve's rule had no address in front: just eighty-eighty to eighty-eighty. Docker reads that as all interfaces, so the door was in the Wi-Fi wall too. Picture a café. A stranger at the next table, on the same Wi-Fi, could send lookups to your retrieve. Locally, retrieve has no key, and each real lookup is a Bedrock search the team pays for.
On November twenty-third, your commit changed that one line. Retrieve's door now carries a sign: residents only, one two seven dot zero dot zero dot one. The comment above it says why: locally there is no API key, and anyone on the same network could call retrieve. The stranger's knock now bounces: connection refused.
Web's door had that sign from its first day, in October, because the bridge has no login at all. You closed the second door; the first was closed on day one.
No. All interfaces inside the container means the container's own walls. The laptop's Wi-Fi wall gets a door only if the publish rule says so, and this rule says loopback only.

## 07:26 — Anatomy of an HTTP request
Word three: request. HTTP is a letter format, and these are the real bytes our voice tool sends to retrieve, caught by a small listener. This is the simplest case, with no caller details yet.
The first line is the request line. The method, POST, means: here is something for you to process. GET would mean: give me something. Then the path, slash retrieve, which picks the function behind the door. Then the protocol version.
Next come the headers, labels on the outside of the envelope. Host names the address the sender dialled; inside Compose, that would be retrieve, port eighty-eighty. Content type says the body is JSON. Content length says how many bytes to expect. User agent names the sender: Python's own URL library. And connection close means: hang up after one reply.
Then one blank line, and the body: the JSON with the question, top k of five, and a search mode.
Our code wrote all of this in a few lines. It sets the content type, adds a key header only if one is configured, and posts the JSON to the retrieve address, once per lookup. In a real call it also adds the caller's age, county and program; episode four opens that fuller letter.
Quick check: which line tells retrieve that the body is JSON? Content type: application slash JSON.
The reply is a letter too. Ask retrieve for slash health, and it answers with a status line: two hundred, OK. Then its own headers: the server is uvicorn, and the content is JSON. Then a body: ok true, mock true.
Before our function ever runs, FastAPI checks the body against a form. The query must be two to a thousand characters, and top k between one and twenty. Send a one-letter query, and FastAPI answers four twenty-two for us: string should have at least two characters.
In the cloud there was one more check. When retrieve has a key set and the letter doesn't carry the X API key header, a guard at the door answers four oh one, unauthorized, before any search runs. With the right key, two hundred. Helen added that guard in Milestone 3.
Quick check: why do you never see that four oh one locally? Because Compose never sets the key, so the check is off. Locally, the guard is the door sign from the last scene.

## 09:51 — Status codes as a vocabulary
The number on a reply is its status code, and the first digit tells the whole story. Two: it worked. Four: you sent something wrong. Five: we, or someone behind us, failed.
Two hundred comes from our code. Four oh one and four oh three come from our guards: retrieve's key reader, and the bridge's origin check. Four twenty-two comes from FastAPI's form. And five oh two is our code saying: the service I depend on failed.
Our own errors always carry two fields: a stable code a program can switch on, and a fixed sentence a person can read. We never forward Amazon's error text. It can contain resource names, called A R Ns, and an A R N contains the team's account number. The full error stays in the server log.
One honest footnote. FastAPI's own answers, like four twenty-two, four oh four and four oh five, keep FastAPI's detail shape. Only the bridge rewrites its four twenty-two.
And whatever fails, the voice agent tells Nova it could not verify, never a figure from memory. Episode four tells that story.
Not retrieve. Our five oh threes are always JSON with an error code. In Milestone 3, for about thirty seconds after a deploy, the load balancer answered with its own HTML page, because it had no healthy copy of retrieve to send you to yet.
Everything so far happened in one network room. But web has its own room: its own walls, its own localhost, its own address. That is where the fourth line fails, and where part two begins.

## 11:38 — Names: DNS
Part two: many machines. Zoom into the web container. It has its own walls, its own loopback, and its own localhost.
Word four: name. Computers dial numbers, but people and programs remember names. DNS is the phone book that turns a name into a number.
When Compose starts our services, it builds one private network for the project, named after your folder, underscore default. That network has its own phone book, with one page per service: retrieve, and web. So inside the network, retrieve is a hostname. The voice agent looks it up, gets a private address, and dials door eighty-eighty directly. No laptop door is involved.
Your Mac reads a different phone book. It knows localhost and the internet's names, but it has no page for retrieve. Ask for retrieve, port eighty-eighty, from the Mac, and curl fails: could not resolve host.
So a name is not a place. It is a page in a phone book, and every machine reads its own book. And the first page of every book says the same thing: localhost means me.
Now you can answer the opening puzzle. Retrieve's health check calls one two seven dot zero dot zero dot one, port eighty-eighty, from inside retrieve, every five seconds, and it works. The voice agent calling localhost, port eighty-eighty, from inside web fails. Why?
Localhost is whoever is asking. Inside retrieve, that is retrieve, and it holds door eighty-eighty. Inside web, it is web, which only holds eighty-seven sixty-five. The letter makes a U-turn, knocks on an empty door, and Python reports: connection refused. The right address from web is retrieve, port eighty-eighty. The team wrote the same idea into a code comment: inside Compose, the retrieve service is a hostname, not localhost.
On the Mac, localhost eighty-eighty works only because of the publish rule. And in Milestone 3, a public phone book turned the service's name into the load balancer's addresses.
One switch decides where the voice agent looks: the environment variable careonex retrieve URL. The cloud Compose file changed only that line for web, plus the key, to point the same agent at the cloud.

## 14:06 — Three ways to talk
Before we return to word five, three boxes need names. Open localhost, port eighty-seven sixty-five. The browser's first letter is a GET for slash. Web answers with index dot HTML, and then app dot J S. Those files, running in your browser, are the frontend.
The backend is web: the bridge in server dot py, plus the voice agent library inside it. Behind it sits the backend's backend, retrieve. And outside, in Amazon's cloud, is Nova Sonic.
Quick check: which box is the frontend, and where does its code come from? The browser. Its files are served by web, from the static folder.
Now, word five again: a connection comes in three styles. The first is REST: a letter. You write, you wait, one reply comes back, and the connection may close. That is our slash retrieve request: out and back in about a second, once per lookup. For a lookup, a letter is enough.
A voice call can't be letters. Your voice has to keep flowing up while Nova's keeps flowing down. And the bridge must be able to push news you didn't ask for: a lookup started, or you interrupted.
So the page opens a WebSocket to slash W S slash voice. It starts life as one ordinary HTTP request on door eighty-seven sixty-five, asking to upgrade. The server answers one oh one: switching protocols. From then on, the same connection is a two-way pipe for the whole call. The first two messages arrive right away: a status note, then ready.
The third style is the bidirectional stream. When the call starts, the voice agent inside web opens a long line to Nova Sonic on Bedrock, where both sides talk at once. Your audio goes up at sixteen kilohertz, Nova's comes down at twenty-four, and events flow both ways. In mock mode this line is fake: the scripted caller never leaves the laptop.
So one spoken question uses all three. The page holds a WebSocket to web. The voice agent holds a stream to Nova. And when Nova asks for the lookup tool, our code writes one REST letter to retrieve.
Quick check: does Nova ever send an HTTP request to retrieve? No. Nova asks for a tool by name, inside its stream. Our own process writes the letter.
The typed path is simpler. Ask in writing sends one REST letter from the page to web's slash API slash ask, and web writes another letter to retrieve. Who opens each line, how long it lives, and what flows: that is the table to remember. Episode three opens every WebSocket message, and episode four follows the tool call.
Each letter waits for its own reply, and the server could never push you interrupted, or Nova's audio, to the page unasked. A WebSocket is one call that stays open both ways.

## 17:09 — Who may knock
Now the two guards, starting with the fences. The bridge has no login. Anyone who reaches door eighty-seven sixty-five could start a Nova session on your AWS login, or send questions to retrieve. Two fences make that acceptable for a laptop demo.
Fence one is the door sign, one two seven dot zero dot zero dot one. Only programs on this laptop can connect, so the café stranger bounces.
But programs on this laptop include every website open in your browser. Their JavaScript runs on your machine, and it can reach localhost. Fence one lets them through.
Quick check: a malicious tab can reach localhost. Which fence stops it? Fence two, the origin check.
Browsers write an Origin header on every request a page makes, naming the site that made it, and the page's own code cannot change it. The bridge accepts exactly two origins: its own page at localhost, and at one two seven dot zero dot zero dot one, port eighty-seven sixty-five. It checks them on the two doors that cost money: slash W S slash voice, and slash API slash ask.
Here is what a foreign origin gets. A typed question from evil dot example: four oh three, forbidden origin. A WebSocket from the same site: four oh three at the handshake, and no WebSocket ever opens. The code asks to close with code ten oh eight, but before the line is accepted, uvicorn turns that into a plain four oh three.
Why not CORS? CORS is the browser's rule about whether a page may read another site's reply. It doesn't stop the request from arriving, and it doesn't cover WebSockets at all. There is no CORS setup anywhere in our code. The team checks Origin itself, on purpose. Marco added the WebSocket check with the page in October, and the same rule on typed questions in November.
Retrieve has no origin check, because its callers are programs, not pages. In the cloud, its guard was the API key. One door stayed open beside it: slash health.
Quick check: why must slash health stay keyless? Its callers are machines without a key: Compose's health check every five seconds, and in the cloud, the load balancer. And it touches no AWS.
One last question about fences. Curl can write any origin it likes.
No. It stops other browser tabs, whose origin the browser writes. Someone running curl is already running a program on your laptop, and fence one already limits who that can be.

## 19:58 — A sealed envelope
The second guard is the seal. Over the internet, letters pass through strangers' machines, so they travel in a sealed envelope. HTTPS is HTTP inside TLS. Only the two ends can open it, and the receiving end proves its name with a certificate.
Follow the third address. The envelope, now with a key label, is sealed on your laptop. A public phone book gives the load balancer's address. At door four forty-three the seal breaks, and a plain letter walks the last hop to retrieve's door eighty-eighty, inside Amazon's private network.
Our code never seals or opens an envelope itself. Uvicorn is started without any certificate, and a search of our source finds none. So we infer that the load balancer opened the envelopes, and episode nine settles it.
Locally there is no envelope at all; every hop stays inside one laptop. Browsers still let the page use your microphone, because they trust localhost. That is why the README says to open the page by localhost, not by a Wi-Fi address.
Quick check: does our Python ever open an HTTPS envelope? Not as a server; the load balancer did that. As a client, calling Bedrock, the AWS library seals our envelopes for us.

## 21:20 — Recap: three addresses, one request
Back to the opening puzzle, with every hop named.
Localhost, port eighty-eighty, from your Mac: through the laptop's loopback door, which the publish rule connects to retrieve's door. Docker's porter moves the bytes, and the retrieve process in the laptop's container answers.
Retrieve, port eighty-eighty, from web: a page in the Compose phone book, straight to retrieve's own door. The same process answers.
The cloud address: a public name, a sealed envelope opened by the load balancer, and a key at the door. A different process answered there: the same recipe, cooked on a Fargate task in Amazon's cloud.
And localhost, port eighty-eighty, from inside web: that is web itself. Nobody is home.
Five words: process, port, request, name and connection. Two guards: the fences, and the seal. Later episodes point back here whenever they use one of them.
Pause here and test yourself with these eight questions. The answers, and commands to try each one on your own laptop for free, are in the exercises.
Next, episode three opens the WebSocket, episode four follows the request inside retrieve, episode six shows how Compose builds this network, and episode nine walks the sealed envelope hop by hop. And remember: you closed one of these doors yourself, on November twenty-third.
