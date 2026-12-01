# CareOneX S2 E8 · To the cloud I: one string changed, so what got built between the two ends of it? A shelf and a taxi: ECR, ECS Express, Fargate, and the Kubernetes we didn't use

## 00:00 — One variable, eight services
On your laptop, the web container finds retrieve at one short address: retrieve, port eighty eighty. For Milestone 3, that one string changed. The same setting pointed at an HTTPS address on AWS, and a second setting carried a key.
The voice code learned exactly one new trick: send the key in a header when one is set. Two lines. Everything else was a new address, not new logic. So between the two ends of that string, what got built?
Quite a lot. On the request's path: a street sign, which is the address. A padlock, the certificate. A receptionist, the load balancer. A fence. And a tiny rented machine, running our container. Behind the scenes: a shelf for the box, a desk that keeps it running, three hats, a locker for the key, a diary, and a fire alarm. And in the corner, a meter, rolling to about six dollars a day.
Those icons are eight AWS services. ECR stores the box. ECS keeps it running. Fargate is the machine. Elastic Load Balancing answers the door. A certificate locks it. IAM roles say who may do what. Secrets Manager holds the key. And CloudWatch keeps the diary and the alarm. None of them existed on your laptop.
All of it was built in one November evening, from the runbook written under your Milestone 3 objective. And all of it was switched off on November 26th, because it billed every hour, even when nobody called. By the end of this video you'll know what each piece is, which ones cost money, and why we never touched Kubernetes.
One riddle to carry with you. The same image is about two gigabytes on the machine that built it, and 547 megabytes on the shelf. And swapping only the model uploaded just 88 megabytes. How can all three be true?

## 01:53 — Two builds
Let's follow the first box that went live, from the laptop to the shelf. The deploy image is two builds, stacked.
Build one is the retrieve recipe you met in episode six, with one switch. A build argument called extras is empty by default. Set it to cross encoder, and both uv sync lines also install torch and the sentence transformers libraries: everything needed to run a cross encoder. That's the heavy part. On Linux the project asks for the CPU-only build of torch, so the box carries no GPU libraries it would never use.
Build two is a recipe of just three instructions. It starts from that crate. It copies one folder into slash models slash reranker. And it sets two settings that switch the reranker on. The trick is the build context. This build points Docker at the model folder itself, the one that holds the model's label file. So copy dot, copy everything here, means: copy the model. Nothing else from the repo can sneak in.
One thin slab lands on top: the fine-tuned model, 88 megabytes. The first boxes carried a model Marco trained on his laptop. The SageMaker model from episode seven arrived later that night.

## 03:09 — Bake it in
On your laptop, the model wasn't baked in. Your cross encoder compose file lends the container a folder. The model stays on the laptop, and a read-only tube reaches into the box.
In the cloud there is no laptop. The tube has nothing to connect to. So the model has to travel inside the box.
That turns out to be a feature. The team compared size, start-up time, versioning and permissions. Baking wins where it matters most: the tag on the box now names both the code and the model. What is running? One answer. Quick check: if the model were downloaded at start-up instead, from where, and what would the task need? From S3, with read permission on the model's path. And a download on every single start.
Two guard rails come with the baked model. The base image sets H F hub offline, so the Hugging Face libraries may never download a model while serving. And the loader refuses any model folder without its label file, so every model in a box traces back to a training run.
One last fact, about where this box was built: on an x eighty-six cloud machine. Hold on to that. It explains the next scene.

## 04:21 — Plugs and sockets: amd64
An image isn't just files. Its programs are machine code, written for one family of chips. Ask Docker which family, and our deploy image answers: linux, amd sixty-four.
Intel and AMD chips speak x eighty-six, which Docker calls amd sixty-four. Apple's M chips, and AWS's own Graviton chips, speak Arm, which Docker calls arm sixty-four. Different spellings, two families.
Our order to AWS has one line for this: CPU architecture, set to x eighty-six. That line is the socket. The image's platform is the plug. When they match, the box runs.
Now a puzzle. Suppose your Mac builds this image and pushes it to the shelf, unchanged. AWS rents the machine, and the task never starts. Its last words: exec format error.
The image is arm sixty-four, but the order asked for an x eighty-six machine. The very first instruction means nothing to that chip, so Linux refuses to run it. AWS starts another copy, and it fails the same way.
There are two ways out. Rebuild for amd sixty-four with docker build x and a platform flag. On a Mac that emulates every instruction, one at a time, so it's slow. Or change the socket to Arm. Those tasks are about twenty percent cheaper, but they need an arm sixty-four image.
Here's a small twist. The plan you were given said: on a Mac this prints arm sixty-four, so ask for Arm. The file that shipped says x eighty-six, because the image was built on an x eighty-six cloud machine. Both are right for their machine. Milestone 5 gets to choose.

## 06:14 — A warehouse shelf: ECR
Now the shelf. ECR, the Elastic Container Registry, is a warehouse for images inside our own AWS account. Its address starts with the account number, so on screen you'll only ever see a placeholder. Inside the warehouse, a repository is one shelf for one kind of box. Ours is called ac215 retrieve.
On each box is a tag: a sticky note with a name you choose. Ours always says two things: which model run is inside, and which code commit. The last tag of the night ends in the commit zero d zero c six f, with Marco's SageMaker run in front of it. Under the tag is the digest: a fingerprint, shah two fifty-six, computed from the box's contents. A sticky note can be moved to another box. A fingerprint can't.
Five commands put a box on the shelf. Create the repository once, with scan on push: every new box is checked against a list of known vulnerabilities. Get login password hands Docker a short-lived pass for the warehouse. Then build the tag from the model's name and the current commit, tag the box, and push it.
Five boxes went onto this shelf in one night. Two carried Marco's laptop model, and three the SageMaker model. Because every tag names its contents, a rollback is simple: point the service at the previous sticky note.
Two habits from the runbook. The commands keep the account number inside variables: use their names, never paste their values. And our team badge may only touch repositories whose names start with ac215, the fence from episode five.
Quick check: you push a new box under a tag that's already used. What happens to the old box? The sticky note moves to the new box. The old one stays on the shelf, reachable only by its digest.

## 08:08 — Only the top slab travels
In the small hours of November 12th, UTC, the team swapped only the model: Marco's laptop model out, the SageMaker model in. The recipe starts from the box that is live, pinned by its digest, not its tag, so it is exactly that box. It deletes the old model folder, and copies in the new one.
The image is about two gigabytes. But the push uploaded only about 88 megabytes.
Images travel as layers, and each layer has its own fingerprint. Before uploading, Docker asks the shelf, layer by layer: do you already have this one? Python, uv, torch, our code: already there, already there. Only the new top layer, the model, actually travels, plus a tiny layer that records the deletion.
That deletion is worth a closer look. Removing a folder in a new layer doesn't shrink the image. It lays a sheet over the old layer, which stays underneath, bytes and all.
And now the riddle. 88 megabytes is that one new layer. 547 megabytes is what the shelf stores: layers compressed, like vacuum-packed clothes. About two gigabytes is the same layers unpacked on the build machine's disk. Same box, weighed two ways.

## 09:32 — Run it the way ECS will
Before renting anything, rehearse on your own machine, exactly the way ECS will run it: same image, same port, same settings. One thing is missing on a laptop. On ECS, the container gets its credentials from the task role. Here, you lend it your own sign-in folder instead.
Then ask for health, and read the answer, not just the status code. The ok field says true. Inside, the reranker block says loaded, true, with the laptop model's run name, and four threads. One real lookup, the MLTSS income question, reranked in 418 milliseconds, after 891 milliseconds of Bedrock search.
Now the twist. Break the model folder and run it again. The server still starts. Health still answers 200, and ok is still true. Only the reranker block says loaded, false, and the log says lookups keep Bedrock's order. A 200 is not the same as working. Read the body.
Quick check: why doesn't a failed model load stop the server? So that lookups keep answering, in Bedrock's order, instead of the whole service going dark.

## 10:41 — What an orchestrator promises
The box is on the shelf, and nothing is running yet. A container on your laptop has one big weakness: close the lid, or let it crash, and nobody brings it back. Who restarts it at two in the morning?
An orchestrator does. It's a program with one job: compare what you asked for with what is actually running, and fix the difference, forever. In ECS words, a task definition is the form that describes one copy: image, port, CPU, memory, settings and roles. A task is one running copy. A service is the standing order: keep this many running, behind this address, and roll in new versions without a gap. And a cluster is just the named area where they live. Ours is called default. It's free, and it was empty.
Watch the loop. Observe: one task running. Compare: one was asked for. Act: nothing. Now the task crashes. Observe: zero. Zero is not one. Act: start a new task from the form. Back to one.
A new version is just a new form. The service starts a task from it next to the old one, waits until its health check passes, and only then retires the old task. Our standing order said: exactly one. Minimum one, maximum one. The default maximum is twenty, and every task bills.
Quick check: scaling is pinned at a maximum of one, yet during every deploy, two tasks ran for several minutes. How? The deploy's extra task isn't counted by the scaling target. It's temporary, and it bills too.
So, the end of part one: a box on a shelf, and a standing order not yet filed. Who keeps that promise, and on what machine?

## 12:26 — One JSON file builds a building
Part two. Just after eleven at night, UTC, on November 11th, one call to AWS filed the order. Three layers answered it. Express Mode is the builder: one call that also puts up the receptionist, the address, the alarm and the diary. ECS is the orchestrator from part one. And Fargate is the rented machine the task runs on.
Without Express, you would do it all by hand: register a task definition, create a load balancer, a listener, a target group, security groups, the service, and the autoscaling. Express folds all of that into one command.
Here is the whole order, thirty-four lines. A name: ac215 retrieve. Three hats: one for the builder, one for the stage hand who sets up each start, and one for our own code. Where the receptionist should knock: slash health. Which box to take from the shelf. And which door it listens on: eighty eighty.
Two settings: the region, and E M F, which prints one metric line per lookup. One secret, by reference only: the key itself is never in this file. The size of the rented machine: four vee CPUs and eight gigabytes. The chip family. And scaling: exactly one copy. The size has a history. The file was born asking for two vee CPUs and four gigabytes, and changed to four and eight later that night. Scene eleven shows why.
That resize sent a new order with the same box, so a deployment is not always a new image: that night saw five images and six deployments. The committed file keeps placeholders for the account, the tag and the secret. At deploy time, a one-line edit fills them into a temporary copy, and one command sends it.
Notice what isn't in the file: no machine, no network, no load balancer. Those are what Express builds for you. Quick check: where in this file is the word Fargate? Nowhere. Express always runs on Fargate. You only say CPU, memory and chip family.

## 14:33 — What it built, and a five-minute birth
One call, and in about five minutes, AWS built all of this. A load balancer with a public HTTPS address. A target group: its list of workers. Security groups: the fences around it. A scaling rule. A log group: the diary for everything the container prints. And a rollback alarm: the smoke detector. Each one was built under the builder's hat.
Two keys were left out on purpose. No cluster, so it used the one called default. No network, so it used the account's ready-made private network; episode nine walks through it. And a detail from episode five: you can look at all of these, but only Express may change them.
Why a receptionist for a single copy? Because the copy's own address changes every time it restarts or redeploys. The receptionist is the address that stays. And it only sends visitors to a copy whose health check answers.
Here is the birth, from the runbook. The service was created. Three minutes and forty-two seconds later, a task started: time to build the load balancer, find a machine, and download the box, 547 megabytes that unpack to about two gigabytes. Thirty-nine seconds later, the receptionist registered it. Forty-one seconds after that: steady. About five minutes in all.
For about thirty more seconds, the address answered with an error page of its own; episode nine explains why. Then health came back 200: model loaded, two threads.

## 16:04 — A taxi, not a car: Fargate
Fargate is the serverless part. Not because there is no server, but because it isn't yours. Owning a machine is like owning a car: you pick it, patch it and park it. Fargate is a taxi. You say how big, you ride, and you pay while the task exists. You never see the engine.
Here, size is speed. The team sent the same lookup twenty times at each size: the MLTSS question again. At two vee CPUs, the median rerank took 976 milliseconds. At four, 559.
And at two vee CPUs, no lookup failed. All twenty came back with passages. So why double the size, and the bill?
Because the reranker has a one-second deadline, and at two vee CPUs it sat right on it. Four lookups in twenty quietly gave up and kept Bedrock's order. Nothing failed, but the fine-tuned model didn't do its job. At four vee CPUs: no fallbacks at all.
Why did doubling help so much? Our one scoring worker splits its maths over one torch thread per physical core: four at the rehearsal, but two on Fargate, at both sizes. A vee CPU on Fargate is a hyperthread, about half a physical core. So at two vee CPUs, those two threads were probably sharing one core. At four, each had its own.
Two other fixes were possible, and left untried: ask torch for four threads, or raise the deadline. The second would stop the fallbacks, but every lookup would still wait about a second.

## 17:45 — The meter that runs with nobody in the cab
Here's the part nobody shows you on day one. The service bills while it exists, not while it's used. The task, the load balancer and its public addresses are all on the meter. That's like the SageMaker training job in episode seven, with one difference: a training job stops by itself. This stops only when you delete it.
Midnight. No callers. The request counter sits at zero, and the meter keeps running: about six dollars a day at four vee CPUs, about three and a half at two. That's why the plan was always: deploy shortly before grading, and delete right after. Episode ten adds up the whole bill.
Quick check: Fargate, the load balancer, Bedrock, ECR. Which ones bill while nobody calls? Fargate, the load balancer and its addresses, by the hour. ECR by the month, in cents. Bedrock only per lookup.

## 18:40 — Canary, and the rollback nobody pressed
In part one, the new task simply replaced the old one. Express is more careful. It starts the new task next to the old one, and sends it a small taste of traffic: five percent, for three minutes, while it watches a smoke detector. Then it waits three more minutes before it retires the old task. That first small taste is called a canary deploy.
A redeploy reuses the same file. Drop the two fields that can't change, the name and the builder's hat, add the service's ID, and send an update. Each of the four recorded updates took between nine and eleven minutes.
Now look at twenty-five past midnight, UTC, on November 12th. A deploy was undone. Nobody pressed a button.
The smoke detector did. It's the rollback alarm, and it goes off when more than one percent of requests fail in two of three one-minute windows. Server errors always count; client errors only from five a minute. Eight minutes later, a retry of the same deploy went through. Why it fired that night is not recorded. But the same night, the runbook gained a warning: during a deploy, test calls with a broken body or a wrong path can trip the alarm.
So the runbook's line, a bad image never takes traffic, is not quite right. A bad image that passes its health check does get its five percent. That's exactly what the alarm is for.
Tag, push, update, wait. That loop is what people call C D, continuous deployment. In Milestone 3 it ran six times, by hand, from the runbook. Our C I builds images, but never pushes them. Episode eleven picks that up.

## 20:30 — Teardown: what goes, what stays
November 26th. Milestone 3 had been graded, and one command switched the meter off: delete express gateway service.
The building came down: the task, the load balancer, the address and its public IPs. And the taxi meter stopped.
Some things stayed. The shelf, with its five boxes, because they cost cents a month and Milestone 5 will need them. Probably the key's locker and the diary too; episodes nine and ten check.
On your laptop, just u i cloud now fails to connect: the address it points to is gone. Milestone 5 can recreate the service from the runbook, after fixing a few stale lines.

## 21:14 — The Kubernetes we didn't use
Now, the Kubernetes we didn't use. Said plainly first: nothing in our repository uses Kubernetes. Here is what stood in for it.
Kubernetes is the open-source orchestrator. It makes the same promise as ECS: keep what I declared running. It just has its own words, and many more knobs. In lecture twenty-two, you watched Google run the brain, called the control plane, while your cluster's worker nodes ran the pods.
Line the two up, and our project translates almost word for word. A pod is a task. A deployment is our service. The YAML manifest is our JSON file. And the ingress is the load balancer Express built.
A health probe is our slash health. The horizontal pod autoscaler is our scaling target, pinned at one. A Kubernetes secret is Secrets Manager plus the stage hand's hat. And kubectl apply is our one create command.
The big difference is at the bottom. In Kubernetes you can see the nodes, the machines your pods run on. With Fargate there are none to see. And the brain: a managed Kubernetes charges a fee for its control plane, while ECS runs its brain with no cluster fee. Underneath, both share one idea: desired state, kept by a loop.
So here's a question for Milestone 5, which wants web, retrieve and the voice agent all in the cloud, deployed on every merge.
Kubernetes starts to pay off when several services share one cluster's machines, with one manifest style for all of them, portable to another cloud. ECS Express still wins on what you don't have to run: no control plane to patch and pay for, about two dollars forty a day on AWS's Kubernetes before a single machine. Our team badge has no Kubernetes permissions at all, and the runbook already works. One stateless service, no permissions, and a brain we'd pay for: that's why not Kubernetes.

## 23:23 — Roads not taken
The project's first plan named Google Cloud: Cloud Run and Vertex AI. What we built is on AWS. Lecture fourteen sorted deployment options in a two-by-two: what you hand over, and who runs the machine. Cloud Run sits in the cell where you hand over a container, and the platform runs it. ECS Express lands in the same cell.
AWS's closest match to Cloud Run was App Runner. It no longer takes new customers, and AWS points people to ECS Express instead, so that's what we used. It behaves like Cloud Run where it matters: hand over an image, get an HTTPS address. And it differs where it cost us. Cloud Run can scale to zero. ECS Express can't.
The service ran from November 11th to the 26th, mostly idle after grading. On Cloud Run, those idle days would have cost almost nothing. On ECS Express, the whole run came to roughly eighty to ninety dollars, by our arithmetic. Episode ten checks it against the bill.
One more road not taken: infrastructure as code, like Pulumi in lecture twenty. We have one JSON file and the AWS command line instead.

## 24:38 — How many microservices? and recap
Back to episode six's ladder: a process, a container, a virtual machine, and Docker Desktop's hidden one. Fargate adds the last rung: one container in its own tiny virtual machine.
So, how many microservices did we run in the cloud? One. Retrieve, with the reranker inside it as a library. Everything else on AWS is a service we call, not one we run. The voice agent and the web page never ran there. And since November 26th, nothing does.
If a teaching fellow asks where your cloud deployment is: in Milestone 3, one container, retrieve with the reranker, ran on ECS Express and Fargate, at four vee CPUs and eight gigabytes, for about six dollars a day. It was deleted on November 26th, because Milestone 4 runs everything locally, and Milestone 5 recreates it from the runbook. And if they ask why not Kubernetes: one stateless service, and no permissions for it. ECS gave us a desired count, canary deploys and a load balancer, with no control plane to run.
Before the next episode, pause and test yourself with the questions on screen. You now know the shelf, the standing order, the taxi and the building. Next time, we send one real request through it.
