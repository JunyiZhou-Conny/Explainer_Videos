# CareOneX S2 E9 · To the cloud II: one URL said 200, then 401, then "reranked in 367 ms". Who said no? One HTTPS request through DNS, TLS, the load balancer, the VPC, three hats and a key

## 00:00 — Three calls, one URL
This is Milestone 3, the night of November eleventh into the twelfth. Our retrieve program is running in AWS, behind a public HTTPS address. A few minutes before four in the morning, UTC, the team shipped one more change: an API key.
Once that deploy had settled, three calls went to the same address. Slash health answered two hundred: alive, model loaded. Slash retrieve, with no key, answered four oh one. No. Slash retrieve with the key answered two hundred, reranked in three hundred sixty-seven milliseconds.
Careful with that number. Three hundred sixty-seven milliseconds is how long the reranker took, not the whole trip. A whole trip at this size took about a second. The server's own log saw the same two lookups, at three sixty-seven and three eighty-eight, so the client and the server agree. By the end of this episode, you'll be able to account for every millisecond.
Here are the three calls as traces through the pieces they pass. The health call stops at our server and never meets the key reader. The keyless call bounces off the key reader. The third passes, visits Bedrock and the reranker, and comes back. Quick check. Which of the three calls never touched Bedrock?
Two of them. Slash health never calls AWS at all, and the four oh one stopped before any search began.
So, two questions for this episode. Same address, three answers: who said no? And how did a password reach a computer nobody ever logged into, without anyone typing it? To answer them, we'll follow one request out of the laptop, across the internet, past a receptionist and a door list, to the one line of our Python that said no.

## 01:47 — The phone book
First stop: the phone book. The voice tool knows a name, but computers connect to numbers. In episode one, inside Compose, Docker kept a tiny phone book: the name retrieve pointed at one container. Out on the internet the idea is the same, but the book is much bigger.
Our address looks like this: a name we were given, then E C S dot us-east-1 dot on dot AWS. Before a single byte of our request leaves the laptop, the operating system asks a helper called the resolver: who is this? The resolver reads the name from right to left. One desk knows who runs dot AWS. That desk points to the one for on dot AWS. And the last desk, run by AWS, knows our name.
It answers with a handful of addresses, not just one. Each most likely belongs to one node of the load balancer, standing in a different building of the region. We'll meet those buildings later. Each answer also has a shelf life, called the TTL. Until it runs out, the resolver answers from memory, so most lookups visit no desk at all.
Notice that we never bought a domain. Express Mode handed us a name under AWS's own, the moment it set up the load balancer, just after eleven at night on November eleventh. The runbook's step five simply asked AWS for that name, and put HTTPS in front of it.
Quick check. Does the phone book give out our container's address?
No. It gives out the receptionist's addresses. Our container's own address is never published. It stays behind the desk. And since November twenty-sixth, when the service was deleted, the name most likely doesn't answer at all.

## 03:34 — The sealed envelope
With an address in hand, the laptop dials door four forty-three on the load balancer, the standard door for HTTPS. That dial is called a connection, and it has to exist before any letter can travel.
But between the laptop and AWS, the letter passes through machines we don't own: the café Wi-Fi, the internet provider, routers in between. So it travels sealed. HTTPS is just HTTP inside an envelope called TLS. Sealing it takes four steps.
One. The laptop says hello, and writes the name of the site it wants on the outside.
Two. The server shows a certificate: a card that says, I really am a name under E C S dot us-east-1 dot on dot AWS, stamped by an authority the laptop already trusts. Our runbook has no certificate step at all, so this card was most likely AWS's own.
Three. The two sides agree on a secret without ever sending it, like two painters mixing the same colour from different ingredients.
Four. The letter goes in, and the envelope is sealed. From now on, the path, the headers, our key and the question are all hidden. Strangers can see that a letter went to that address, and roughly how big it was, but not what it says.
And this happens again for every lookup, because our client hangs up after each answer. At home on the laptop there is no envelope at all: timing a local call shows zero seconds spent on TLS.

## 05:10 — Where the seal breaks
So where does the envelope get opened? Not in our code. Our server is started with a host and a port, and nothing else: no certificate, no key file, no TLS at all. Nowhere in our source is there a certificate.
The best explanation, and the team's own sketch draws it this way, is that the load balancer opens the envelope, reads the letter, and hands it on unsealed, inside AWS's network, to door eighty eighty. The sketch labels only the first hop as HTTPS.
Which means the load balancer can read everything in the letter, our key included. Is that a problem?
It is AWS's own machine, the plain hop never leaves our private network, and the task's door list most likely admits only the load balancer. If that weren't enough, you would seal the last hop too, with a certificate inside the container, and then you would have to look after that certificate.

## 06:15 — Through the receptionist
Episode eight built this desk. Now we walk through it. Behind door four forty-three sits a listener, the rule book for that door. The rule we infer is simple: letters addressed to our name go to our clipboard, the target group, which lists our one worker at port eighty eighty.
The receptionist reads where a letter is going. It never checks who sent it.
And the clipboard isn't fixed. During the key deploy it held two workers for about eight minutes. The new one checks the key. The old one was built from code with no key check at all. For three minutes, five percent of visitors went to the new one. Then the old row drained, and at three fifty-five it was removed.
Quick check. At three fifty, a keyless call to slash retrieve came back two hundred. Is that a bug?
No. The receptionist most likely picked the old worker, whose code had no key check. That's why the team tested only after steady state, and why one address can give different answers, depending on the moment.

## 07:18 — The knock on /health
How does the receptionist know a worker is healthy? It knocks, on the path we gave it: slash health. Each knock our server answers becomes one line in its log.
The team's log search found about fourteen and a half thousand lines in the eighteen hours the service had existed, against just eight real lookups. That's about thirteen lines a minute. Most of them are probably knocks, and each node of the load balancer likely knocks on its own.
Right after the first deploy, the team saw thirty seconds of the desk's own HTML page: five oh three, service temporarily unavailable. The worker was fine. The desk's route to our name was still settling. Rule of thumb from episode one: an HTML five oh three comes from the desk, and a JSON five oh three comes from us.
And our slash health is deliberately humble. It never calls AWS, and it stays OK even without the model. The reranker's loaded flag tells the difference.
Thirteen knocks a minute would bill Bedrock all day, lookups or not. And when Bedrock has a bad minute, the knocks fail, the desk marks a perfectly good worker unhealthy, visitors get the HTML five oh three, and ECS replaces a healthy box. A health check should test this box, not the things it depends on.

## 08:48 — The neighbourhood
Where do the desk and the worker actually live? AWS's region, us-east-1, is like a city of separate buildings, called Availability Zones. Each has its own power and network, so a failure in one shouldn't take down another.
Every AWS account gets a default VPC there: a private, walled town. Ours had six public subnets, most likely one street per building. Public means the street has a road to the internet gateway, the town's gate to the outside. The team left the network section out of the request on purpose, so Express used exactly this town.
The load balancer stands in several buildings at once. Those are the handful of addresses the phone book returned. Our worker, the task, stands in one street.
On the laptop, Docker's porter forwarded a port into the container. Here there is no porter. Fargate plugs a network card for the task into its street. Three things hang on that card: the private address the clipboard lists, a public address, and a security group, which is a door list.
Every public address costs half a cent an hour, used or not. The runbook's own estimate works out to three to seven addresses: two to six for the desk's nodes, and one for the task.
So here is a puzzle. The task had a public address of its own.
Not if the door lists do their job. There are two on our route. The load balancer's list is checked the moment you dial four forty-three, before any envelope is sealed, and it most likely says: anyone may. The task's list is checked at eighty eighty, and most likely says: only the load balancer may. So a stranger aiming straight at the task is turned away before a handshake even starts. And even then, slash retrieve would still want the key.
The course's lecture sixteen shows a stricter layout: the task in a private street with no public address, its road out through a NAT gateway. Safer, and one more hourly meter. For one course service with a key at the door, public streets were the pragmatic choice. And the unsealed last hop runs between two door lists, inside our own town.
Here is the whole route so far. The phone book, door list A, the seal, the receptionist, the clipboard, door list B, door eighty eighty. Every one of them let the request through. The no came from inside the box, and so did a key nobody typed.

## 11:21 — Three hats, one start-up
Part two: who is allowed, and as whom. Our express service JSON names three roles, and now we can see why there are three. Each role is a hat that a machine, not a person, puts on. And each is worn by a different machine, at a different moment.
The first is the infrastructure hat. ECS itself wears it whenever the service is created or changed. On November eleventh, just after eleven at night, it built the load balancer, the target group, the door lists, the scaling rule and the rollback alarm.
The second is the execution hat. The ECS agent that starts our box wears it. At three forty-seven, for the key deploy, the agent used it four times: it logged in to the image shelf, pulled our image, fetched the secret from its locker, and connected our printed output to the log book. All of that happens before our code runs.
Only then does our Python start. On the first night, loading the reranker model took about four and a half seconds, and then the knocks were answered.
The third is the task hat, worn by our running Python. Whenever retrieve calls AWS, the call is signed with this hat's temporary keys. On the first lookup that's three calls: S T S, to ask which account this is. S3, to read the knowledge base pointer. And Bedrock, to search. After that, only Bedrock, because the first two answers are remembered.
On the laptop, that same code used your SSO badge, through the mounted AWS folder. In AWS there is no laptop and no profile, and the code doesn't change. Boto3 looks for keys in a fixed order, and inside the task it most likely finds the hat's keys at a private credentials address.
Look at the brims. The builder hat trusts ECS itself. The other two trust the part of ECS that runs tasks. And every trust names our account, so nobody else's ECS can wear our hats. Who may hand these hats to ECS in the first place? That was PassRole, in episode five.
One footnote. The task hat is also allowed to read our secrets, but our Python never does, because the execution hat already delivered the key. This is lecture fourteen's distinction, in AWS words. The key decides who may call the service. The task hat decides what the service may do.
It fails at task start, before our code runs. The agent can't redeem the secret, so the new task never starts. With no new healthy worker, the deploy gives up and the old task keeps serving, as in episode eight. With no old task, callers would get the desk's HTML five oh three. Our Python never sees it. The failure belongs to the execution hat.

## 14:16 — A key in a locker
So how did the key get into the box? It was never typed, pasted or committed. At two in the morning, UTC, one command rolled twenty-four random bytes, forty-eight characters, and wrote them straight into Secrets Manager, a locker AWS keeps. It did that inside a nested command, so the value never even reached the screen.
What came back was a claim ticket: the secret's ARN, its full address, with a random tail that AWS adds. A ticket can be written anywhere, because it isn't the secret.
The ticket, not the key, went into our JSON, under secrets. So the task definition holds a ticket too. Anyone reading our repository, our image or the task definition finds only a ticket.
Only when a task starts does the execution hat walk to the locker, redeem the ticket, and hang the key inside the box, as an environment variable called CareOneX API key.
Quick check. Where is the key written in our repository?
Nowhere. Only a placeholder for the ticket. Redeeming the ticket takes an identity in our account that may open A C two fifteen lockers: the two ECS hats, SageMaker's hat, and every teammate's SSO badge, including yours. That's why episode five says never to print it. One more consequence, most likely: change the secret, and nothing happens until a new task starts. The locker costs about forty cents a month while it exists.

## 15:46 — The key reader
Here is the no from the hook. It came from a seven-line function of our own Python, called require API key. The plan you wrote asked for it, and the objective five commit built it.
FastAPI lets us hang a check in front of any route. Slash retrieve, slash rerank and slash corpus each have one. Slash health, the home page and the docs pages don't, and none of those touches AWS.
The check reads the x API key header, reads the environment variable, and compares them with compare digest. Why not a plain equals? A plain comparison stops at the first wrong character, so it answers slightly faster the more wrong a guess is. Over many tries, that leaks how close you are. Compare digest always reads to the end.
And the key reader stands before the form checker. Re-enacted on a laptop with a practice key, no key and a broken body gets four oh one, not four twenty-two. Only with the right key do you learn that the body is wrong. The form itself is no secret, though: the docs page publishes it.
Now the other side. The voice client reads a different variable, CareOneX retrieve API key, and writes it on the envelope. One name is compared, one is sent, and the same value must sit in both.
They live in different programs on different machines. One holds the value to compare, the other the value to send, and nothing forces their names to match. Each side's unit tests fake the other side, so only a test that runs both ends together would notice if one name drifted. That's the integration test in episode eleven.
One honest footnote. With no key configured, the check is simply off. That's how just up runs on your laptop, and why its port is fenced to one two seven dot zero dot zero dot one.

## 17:48 — The whole trip, timed
Now the whole trip, timed, with the team's own measurements at four vee CPUs. The laptop sends. The phone book usually answers from memory. Door list A lets the dial through. Connect and seal, again for every lookup. Then the receptionist, the clipboard, door list B, door eighty eighty, and the key reader.
Then the handler. For our MLTSS question it runs two Bedrock searches at once, the main one and the curated summary. The searching took about three hundred fifty-four milliseconds. Then the reranker sorts ten candidates and keeps the best five, in about five hundred fifty-nine.
Together that's about nine hundred thirteen. The client measured about one thousand and sixty from end to end. So everything we drew in part one, the phone book, the connection, the seal, the receptionist and the trip back, costs roughly a hundred and fifty milliseconds. That's a rough budget, arithmetic on medians, and it also holds the handler, the JSON, and the wait for the slower of the two searches.
Quick check. At two vee CPUs, the whole trip took about one and a half seconds. Network or CPU: which one made it too slow?
CPU. The leftover was about a hundred and fifty milliseconds both times. What clearly changed is the rerank column: nine hundred seventy-six milliseconds down to five hundred fifty-nine, and fallbacks from four in twenty to none. At two vee CPUs, the reranker sat right on its one-second deadline. That's why the team doubled the task size, instead of hunting for network savings.
The voice tool would wait up to twelve seconds before giving up, more than ten times the actual trip. A phone conversation can't wait that long. The code itself notes that a single lookup already overshoots the one-second turn target.
The very first lookup after a start also pays for the S T S and S3 calls, once. And in lecture twenty-two's Kubernetes words, this is the same journey: ingress, service, pod, here a load balancer, a target group, and a task.

## 19:56 — The laptop end
Back on the laptop. Episode eight showed the two lines Milestone 3 changed in the compose files: one address, and the key. Now you know why the second had to exist: our key reader wants it, and without it, Compose refuses to start.
A real call in just U I cloud holds three conversations at once. The browser talks to web over a WebSocket, on your laptop. The voice agent talks to Nova Sonic over a sealed stream to AWS, exactly as in Milestone 2. And each lookup now leaves the laptop as its own sealed request to the load balancer. Milestone 3 moved one arrow out of three.
The service was deleted on November twenty-sixth. So just U I cloud and just smoke cloud now call a name that no longer answers, and they fail to connect.

## 20:46 — A to-do list for M5
Milestone 5 plans to rebuild this service from the runbook. So let's run it the way the next person will, in a fresh terminal. At step four, the command that fills in our JSON reads a variable called secret ARN. In a fresh shell it's empty, so the ticket is filled with nothing.
Quick check. Why did nobody notice?
Because step four hasn't run since that line was added. The only create ran at eleven at night, and the edit came four and a half hours later. Every later deploy, the key deploy included, went through step eight, which looks the ticket up itself.
Step six has a second surprise. Its test loop sends no key, so once the key exists, every call is a four oh one, and the little check that prints the rerank status crashes.
So here is the to-do list. Define the secret ARN before step four. Add the key to step six's test. Make the page's status light knock on port four forty-three for an HTTPS address, not port eighty, which may not even exist on the desk. And while the service exists, run the few read-only commands that settle every purple tag. None of this is hard, and all of it is cheaper before the meter starts.

## 22:02 — Recap: one request, three hats, one key
One more time, the whole trip. A name in the phone book. Door list A, at four forty-three. The sealed envelope, opened at the receptionist. The clipboard. Door list B, at eighty eighty. And the key reader.
So, who said no? Not anyone in AWS. A seven-line function of our own Python, behind a receptionist who lets everyone in and a door list that admits only the receptionist. And the key reached the box because the execution hat redeemed a ticket at start-up, never because anyone typed it.
If a teaching fellow asks why strangers can't use the service, that's your answer: the load balancer lets everyone in, our key check stops them, and the key came from Secrets Manager at task start. If they ask where the cloud deployment is: one ECS Express task behind a load balancer in Milestone 3, deleted on November twenty-sixth, to be recreated in Milestone 5.
Milestone 4 runs on the laptop, and the README lines that still advertise the deleted address are worth fixing before tonight's deadline.
Pause here, and try these eight questions on your own.
Next time: the log lines this box printed, and the dollars it cost.
