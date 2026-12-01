# CareOneX S2 E0 · Which milestone is which? The map of CareOneX

## 00:00 — The dead link
Our team's README still tells a teaching fellow how to call our API in the cloud. It gives a base address, hidden here as service URL, and one promise: the service stays up until Milestone three is graded. Follow that address, and you find an empty space where a server used to be.
Try the recipe that points our page at that service: just U I cloud. It stops before it starts, because the API key is not in the shell. And even with the key, the README itself says what comes next: the team deletes the service after Milestone three, and from then on, requests fail to connect.
The cloud is simply someone else's computer, rented by the hour. We rented one from November eleventh to November twenty-sixth, at about six dollars a day, to run one of our services, called retrieve. Then we gave it back, so the link goes nowhere.
And yet, on a laptop that has never seen AWS, clone the repository and type just demo. Two containers, retrieve and web, report healthy, and a browser page opens with a working voice agent and a small badge: Mock mode, no AWS. The first run takes a few minutes to build; after that, seconds.
One note before we go on: the labels on every claim. Read in code, team notes, measured, inferred for our own guesses, and captured live for real outputs with the ids masked. The repository is public, so the old address, the knowledge base and the account number always appear as placeholders.
So the thing we call the app cannot simply be the thing in the cloud. What exactly is the app, and where does it run? In this episode, we draw the map.
It replaces the two pieces of Amazon we call: the voice model, and the search over our library. A scripted caller and fourteen bundled passages stand in for them, behind the same doors. The page and the two containers are the real ones.

## 02:06 — One request, three milestones
Here is a puzzle. The same kind of question has been answered by three different apps, at three points in time. Each answer came back in the same kind of envelope: a small piece of JSON.
October twentieth, the evening Milestone two was handed in. A laptop asked the real library directly, through a command line tool: no server, no HTTP. To be honest, that day's test asked about the JACC program, not MLTSS. It got three passages back in about twelve hundred milliseconds. Notice what is missing: there are no rerank fields at all, because nobody had built the reranker yet. And three of these October fields will later be retired.
November eleventh, Milestone three. Now the question is the one this episode follows: what is the income limit for MLTSS in New Jersey? It travels over HTTPS to a rented machine in AWS, with a secret key in the header. The answer carries new fields: rerank status, used, and five hundred and forty-five milliseconds of reranking. A small model we trained has re-ordered the passages.
Today, Milestone four. After just demo, the same body goes to retrieve on the laptop. The knowledge base id reads mock, and the answer comes from fourteen passages in one JSON file. The top passage still says two thousand, nine hundred and eighty-two dollars a month for a single applicant. The code explains why this is fair: the response is a real retrieval result, with exactly the fields of a Bedrock answer; only the ranking differs.
Do not read the three latency numbers as a race. They time the search alone, reranking is counted separately, and the mock's zero means no network at all.
Line the three envelopes up, and the shared fields form a band: query, top k, latency, passages. That band is the contract. All three writers hand back the same kind of Python result, turned into a dictionary. The command line, the HTTPS route and the mock are just three ways in. What changed most is not the envelope, but who writes it, and where.
Two fields give it away. Rerank status goes from missing, to used, to not requested. And the knowledge base id is either the real one, hidden here, or the word mock. A latency of zero is a bonus clue.

## 04:44 — Two halves, then a third
Why does any of this exist? It is nine in the evening, and a family realises that Mom needs help at home. The offices are closed until morning. Our agent answers that call now, from approved documents only, and takes a request for a call back.
Season one drew the system in two halves. One builds the library: six pipeline steps turn a list of twenty-five public documents into a searchable knowledge base. The other answers a caller: the browser, the voice agent, Amazon's Nova voice model, and a lookup in retrieve.
Later, a third half grew beneath them: measure and improve, with the evaluation sets and the reranker. One warning about a word. The data pipeline is those six containers that build the library. SageMaker Pipelines, in Milestone three, is something else: a training recipe on AWS. Now let us stack all of this in time.

## 05:41 — A cake in four layers
Start with the account. One AWS account holds two tenants behind a glass wall: Nadir's real production on one side, and on the other our course project, whose names start with ac215. One rulebook, the permission set, says what our logins may touch.
Layer one, September twenty-ninth: the account side is done. Our sign-in door, the rulebook, and permission to call exactly one model, Nova two Sonic. This layer is still there today.
Layer two is the library and the app, built in October for Milestone two. On October third, the rulebook widened to S3, S3 Vectors and the knowledge base. The first commit lands on October fourth, and on October nineteenth the repository gets its shape: the source folder, the browser page, and a first CI file. Milestone two is a layer of code.
Layer three is cloud training and compute, for Milestone three, in November. Each new kind of AWS thing needed a new key, so the rulebook climbs like a staircase: SageMaker and the image shelf on November fourth, then the service, logs, alarms and secrets on November eleventh. Once, a bigger key was asked for and declined, because it would have reached production next door. Milestone three is a layer of rented machines, planned under your objective; as far as we can tell, its deploy runbook was written in agent sessions.
On November twenty-sixth, its serving part was given back. The shelf, the locker and the alarms are still there, for a dollar or two a month.
Layer four, Milestone four, is packaging and proof. Compose profiles, one command to start, mock mode, continuous integration, three levels of tests, and a design document, with no new AWS at all. Now look at whose name git records on the profiles, the local-only ports, mock mode and the CI file. You shipped this, and this is the map of it.
Above it waits a ghost layer: Milestone five, the whole app in the cloud, deployed on every merge.

## 07:48 — Three places code runs
So where does code run in Milestone four? In three places. First, the laptop. Our own code runs there as two containers, retrieve and web, each behind a door that only the laptop itself can reach: port eighty-seven sixty-five for the page, port eighty eighty for retrieve. The voice agent is not a separate service. It is a library inside web.
Two arrows join them. The browser keeps a WebSocket open to web, a phone line where audio goes up, and audio and notes come down. When the caller asks about a program, the voice agent sends a plain HTTP request to retrieve, inside the laptop. The page in your browser is the frontend. Web, with the voice library inside, and retrieve, are the backend.
Those two are our microservices. Six more containers, the pipeline jobs, run once, by hand, to build the library, and a smoke test makes nine in all. A container is a sealed lunch box of a program; episode six opens it.
Second place: AWS. Here runs Amazon's code, not ours, and we pay per call. Web holds a phone line to Nova two point five Sonic, the voice that listens and speaks. Retrieve asks the knowledge base to search, and reads from S3 which knowledge base to use. And STS, the who am I desk, checks who we are.
Every one was just labelled. Bedrock, for the Nova voice and for the knowledge base search, which embeds the question with Titan. S3, for the name of the knowledge base. And STS, for who am I. Just demo calls none of them.
Switch to just demo, and every arrow out of the laptop goes dark. Fakes take the place of Nova and the knowledge base, behind the same doors, so a stranger or a robot can run the app with no account.
Now rewind to mid November. For fifteen days, retrieve also ran inside AWS: one copy, on a rented computer with four virtual CPUs, behind a padlocked address. That is the only service of ours that ever lived there; the voice agent never left the web container. Our training code visited a handful of times, for minutes each, and one graded training job cost about seven cents. Then, on November twenty-sixth, the service was deleted.
Third place: GitHub's machines. Every push borrows a fresh computer that checks the style, runs the unit tests, measures coverage, tests retrieve over real HTTP with a fake Bedrock, builds all eight images, and clicks through the mock page in a real browser. No job has AWS credentials. When it finishes, the machine is thrown away.
So our code runs for real on the laptop, Amazon's code runs per call in AWS, and our code runs again on GitHub, only to check it. Which means the container half of your episode one is partly Milestone four.

## 10:56 — 21,154 lines at a glance
How much code is all this? Count every Python, JavaScript, HTML and CSS file in the repository, with the tests set aside: twenty-one thousand, one hundred and fifty-four lines. Each tile here is one folder, sized by its lines.
Now colour them by job. Blue tiles run during a call: the page, the voice agent and retrieve. Green tiles build the library. Grey blue tiles measure and improve it: evaluation, the biggest folder of all, and the reranker's training folder. Two small grey tiles are a saved web page and some config.
Follow one question through the code: from the page, over the WebSocket into web, through the voice agent, out to Nova and back, then into retrieve. Add up those tiles and you get about six thousand lines, roughly twenty-eight percent. That is an upper bound, and our own estimate: not every line in the voice folder runs on a call.
Beside each tile, the hatched strip is its tests. There are twelve thousand, three hundred and thirty-one lines of them, more than half as much as the code. The small sync step even has more test lines than code.
So most of our code never talks to a caller. It builds the library once, or it measures and improves it. That is normal for a machine learning system. Whenever a later episode opens a file, place it on this map first; episode two walks every folder.

## 12:24 — Then vs now
Season one described this project on October tenth, and it was right about its day. Since then, three facts have changed how the app runs, and each one is a single commit.
On October nineteenth, the laptop microphone gave way to the browser's, with everything running in containers.
On October twentieth, the default voice model moved from Nova two Sonic to Nova two point five.
And on November twenty-third, retrieve stopped listening on every network, and now answers only the laptop itself. When you see a placeholder like team account id, that is deliberate, because the repository is public.
Inside the web container, as a library. The microphone is the browser's, and the sound travels over a WebSocket. It is still on the laptop, and never on AWS.

## 13:23 — Your guess, graded
Now your own guess: episode one, the cloud infrastructure, seems to be Milestone three, and episode two, how the app runs, seems to be Milestone two. Let us grade it, topic by topic.
The rented machinery, the image shelf, the service, the load balancer, the secrets and SageMaker: right, all Milestone three. The pipeline, retrieve, the voice agent and the page: right, Milestone two. The account and the Bedrock pieces: partly, because they are older than Milestone two. Docker, continuous integration and the tests: partly, because they were born early but finished in Milestone four. And Kubernetes: no milestone at all.
So you were mostly right, with four corrections. One: only the cloud compute is Milestone three; the AWS foundations came first. Two: CI and testing are Milestone four, and they are not cloud, because they run on GitHub's machines with no AWS keys. Three: how the app runs is Milestone two at its core, with stamps from three and four. Four: some of your topics belong to no milestone at all.
A search for Kubernetes across the whole repository finds nothing. In Milestone three, ECS Express kept one copy running instead. We wrote no infrastructure as code: the deploy was the AWS command line and one JSON file. And there is no continuous deployment.
What your two episodes left out is Milestone four itself. It changes how the app is started, checked and explained, not what it does: the whole application on a laptop, started with one command, checked by CI on every push, with tests and a design document.
It hands in five things. The design document. The frontend wired to the API, with one command to start it. CI. Tests, with at least half the code covered. And the test documentation. One team extra is still open: a short recording of a real voice call. Much of this layer carries your name.
Only CI. The build job builds the images but never pushes them, and nothing deploys on merge. That would need AWS credentials in CI, and it is planned for Milestone five.

## 15:51 — The route
Here is where your two episodes went. Your episode two became arc A, how the app runs: the addresses and requests, a map of every folder, and one spoken question followed in two parts.
Your episode one became arc B, the cloud and the machinery: the sign-in badge, one line of code into a container, the training run, the shelf and the rented computer, HTTPS and the key, and finally what was watched and what was billed.
Its testing half peeled off into arc C, for Milestone four: one push through CI, and Milestone four decoded. The second part of episode six, about running the containers, sits on both lines.
Pick a track by the question you have right now. For Milestone four, take the fast track: this episode, then episode six part two, three, eleven and twelve, a little over two hours. To understand how the app runs, ride arc A. To understand the cloud, ride arc B.

## 16:51 — Recap and test yourself
To recap. Four layers: the account, the library and the app, cloud training and compute, then packaging and proof. Three places code runs: the laptop, AWS, and GitHub's machines. At most about twenty-eight percent of the code runs on a call, and probably less. Your guess, with four corrections. Five things to hand in, and three arcs to choose from.
Before the next episode, test yourself. Pause on each question, and answer it out loud. If one of them stops you, the route map tells you which episode answers it.
