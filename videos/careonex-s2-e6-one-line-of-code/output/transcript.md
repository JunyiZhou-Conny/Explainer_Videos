# CareOneX S2 E6 · One line of code: how an edit in src/ becomes a box on your laptop, and why one command starts only two of nine

## 00:00 — One file, one command
Picture a grader on November twenty-second. They clone our repository and type the most natural command in the world: docker compose up. Until the next day, that one command started all nine of our services.
What happened next depends on whose laptop it is, because our containers only get AWS credentials from the laptop's own sign-in. On a grader's laptop, seven containers fail at their first AWS call: no bill, just a wall of red errors. On a signed-in teammate's laptop, it is worse. The pipeline fills a bucket and starts a billed knowledge base ingestion, and the voice smoke test sends a recorded question to Nova Sonic, also billed.
On November twenty-third, you changed one file. Today the same command starts two services, and neither of them calls AWS until someone asks a question.
The same day, you locked retrieve's door to this laptop only, and gave web a health check of its own. Episode one told you why those matter. This episode is about how.
Same code, same Dockerfiles, one file changed. To see why that was enough, we will follow one line of code from your editor into a layer, an image, a container, a network, and a door on your laptop. By the end you will know what a container really is, what our nine services are, which two start and why, and what happens in the sixteen seconds after you type just up. Most of what you will see in part two, you built.

## 01:33 — Houses and apartments
Is a container a small virtual machine? Most people think so. Let us climb a ladder and find out, one rung at a time. Start with no containers at all. A program running on a computer is a process. Every process on the machine shares one floor: one set of files, one list of processes, one network card. Start our retrieve server twice, and the second copy crashes, because port eighty eighty is already taken.
A container is that same ordinary process, with walls around it. The Linux kernel gives it its own view of the files, which come from the image, its own list of processes, where it is number one, its own network card, and its own users. Those walls are called namespaces. The kernel can also put a meter on each apartment, capping how much processor and memory it may use. Those are called C groups.
Now step outside the walls. From the host, the same process has an ordinary large number, like any other program. One process, two names. Nothing was copied or emulated.
And all the apartments stand on one foundation, one shared kernel. That is why a container starts in about a second, and why an image carries no kernel and boots no operating system. Ours were roughly three hundred to seven hundred and forty megabytes in the Milestone two snapshot.
Quick check: two containers both listen on port eighty eighty inside. Do they clash? No. Each apartment has its own network card. Only the doors on the laptop itself must differ.

## 03:09 — The hidden VM
A virtual machine is different. It is a separate house with its own foundation: a whole computer in software, with its own kernel, booted from scratch.
Here is the twist. A Mac has no Linux kernel, so Docker Desktop quietly runs one small Linux virtual machine, and every one of our containers lives inside it. The memory you give Docker in its settings is that machine's memory. Our README asks for at least four gigabytes, because when the machine runs out, a build is killed with exit code one hundred thirty-seven.
One more rung. In Milestone three, Amazon ran our retrieve image on a service called Fargate, where, as far as public descriptions go, each task gets its own tiny virtual machine. There, a container really does sit inside a VM, but one Amazon runs, not you. Episode eight climbs that rung.
One. It lives inside Docker Desktop's virtual machine, and both containers share it. The Mac's own kernel is not Linux at all.

## 04:23 — A Dockerfile, line by line
Now the recipe for the box. A Dockerfile is read from top to bottom, and each line that changes files becomes one saved layer. Here is the one for our data service, the first step of the pipeline. Line one asks BuildKit, Docker's modern builder, for a newer dialect, the one that allows a cache folder that survives between builds but never ends up in the image.
Line two starts from someone else's box, a slim Linux with Python 3.12 already inside. Its name is a tag that follows the three twelve line, not a fingerprint of one exact image. Our README calls it pinned; pinned to Python 3.12 is the accurate phrase. Line five borrows a single file, the uv tool, out of another image.
The four E N V lines are settings, sticky notes on the box rather than files, so they add a thin strip, not a slab.
Then the important part. Copy in the wish list and the receipt, pyproject dot toml and uv dot lock, and install exactly what the receipt says. Libraries only, none of our own code yet.
Only then copy our own code, and the list of twenty-five sources, which is baked in, so editing it needs a rebuild. A second uv sync installs our package, so the command careonex data exists. Why two installs instead of one? Hold that thought for two scenes.
The chunk service's Dockerfile is the same recipe in fourteen lines. Six of the other seven look like this. One does not, and we will see why it matters.

## 05:58 — Who runs, as whom
Next, who runs inside. The box creates an ordinary user called app, number one thousand, and switches to it, so the program never runs as the all-powerful root. If a bug ever let someone run commands inside, they would not be root. The user's home folder is slash home slash app, exactly where Compose later lends your AWS sign-in. Nothing secret is ever baked into the image.
The last two lines say what the box runs. ENTRYPOINT is the program, careonex data. CMD is its default argument, status. In the compose file, a service's command replaces only the argument. So one image becomes two services: data runs ensure buckets, and ingest runs ingest.
Quick check: ingest has no Dockerfile of its own. What does it run? Careonex data ingest. It borrows the data image and swaps the argument.

## 06:53 — Layers and the cache
Here is the chunk image as a stack: seven slabs of files and two thin strips of settings. Docker keeps every layer it has ever built, and reuses it as long as the instruction and its inputs have not changed.
Edit one line of the chunker. Docker walks up the stack. The base, the uv tool, the settings, the wish list and receipt, and the big library install: all unchanged, all cached. The first layer whose input changed is the copy of our code. That layer, and every layer above it, is rebuilt: three slabs, a few seconds. The user line rebuilds too, although nobody touched it, simply because it sits above the break. It comes after the code on purpose: the same line hands the app folder to the app user.
Now edit the receipt instead. The break moves down, so the slow library install runs again. That is the answer to the two installs: libraries first, code second, so the common edit, a change to our code, skips the slow part.
Quick check: you touch the chunker file without changing a single character. What rebuilds? Probably nothing. BuildKit compares contents, not timestamps. Exercise four lets you check.
Now the exception. Here are the four middle lines of the web service's Dockerfile.
The copy of web breaks, and yes, uv sync runs again, every time. Web's Dockerfile has no libraries-only layer: its one install sits above the code. The uv download cache keeps it from fetching everything again, but the step still runs.

## 08:35 — Wish list and receipt
Those two files deserve a closer look. The pyproject file is a wish list. For the extract service it says: boto3, at least version 1.35, a PDF reader, an HTML parser, and two more. The uv dot lock file is the receipt: every package that was actually chosen, its exact version, and a fingerprint of its bytes.
Dash dash frozen in our Dockerfiles means install exactly the receipt, never shop again. So a build next month installs the same bytes as a build today.
Every code folder keeps its own wish list and its own receipt: eleven receipts, over twelve thousand lines. That is what one container per step buys. The chunk container carries about thirty packages, not retrieve's sixty-eight or web's forty-seven. Only extract carries the PDF parsers. And among the images, only retrieve can carry torch, and only when it is built with an opt-in extra. Notice that the receipts follow code folders, not services. Ingest has no receipt, because it borrows data's image, and the reranker has a receipt but no service at all.
The price is eleven receipts to keep honest. Quick check: someone adds a library to the chunk wish list and forgets to update the receipt. Who notices? C I does. On every pull request it asks each folder whether the receipt still matches the wish list, before any image is built.

## 10:03 — Same files, two images
One more idea before the image is done. A build can only see the folder you hand it, called the build context. Seven of our services hand over just their own folder.
Web is different. The live voice agent is a library that web imports from its sibling folder, voice. So web hands over the whole source folder, and a dot dockerignore file keeps tests, data folders and audio recordings out.
The smoke test builds from the voice folder alone, with its own ignore list, which does not mention recordings. So the same file, question dot wav, ends up inside the smoke test's image, and not inside web's.
Quick check: in mock mode, why can't the fake caller just play that recording? Without Nova, nothing turns speech into words. The fake never decodes audio; it waits for half a second of any sound and then reads its script. The recording would mean nothing to it, and it is not in web's image anyway.
Now follow our one line all the way. Edit the about text in retrieve's app dot pie. Your source folder is not lent to the container; the code is baked in. So nothing changes until a build makes a new image and Compose replaces the old container with a new one. That is why just up and just demo pass dash dash build every time. Skip it, and the old box keeps serving the old text.
So now we have eight images on a shelf. But there are nine services, and only two start when a stranger types one command. That is part two.

## 11:38 — What are our microservices?
First, four ideas from before, in case you are starting here. A container is an ordinary process behind walls, sharing the computer's kernel. An image is a stack of layers with our code baked in, so an edit means a rebuild and a new container. An image names a program, and Compose can swap its argument, so one image can serve as two services. And a publish rule decides who outside may knock on a container's door; ours says only this laptop.
Three words we will need. The bridge is the program in web that serves the page and relays your microphone to the voice agent. Uvicorn is the web server that runs our Python apps. And an intake is the callback form the agent saves when a caller wants a person to call back.
Now the question a teaching fellow will ask: what are your microservices? Give the textbook meaning first. Microservices are separate programs, each deployed on its own, that talk to each other over the network. In that sense we have two. Web calls retrieve over H T T P.
Beside those two sits a pipeline of six one-shot jobs that never talk to each other, only to a storage bucket, and one test. Retrieve is the search service; the reranker is a library inside it, switched off locally. Web serves the page and runs the voice agent inside itself, as a library. There is no voice container for the live call. The test is called voice smoke, a name you gave it on November twenty-sixth, so it says what it does.
So, in one breath. Nine services, eight images, two by default, one service ever on AWS: retrieve, as a heavier deploy image. Our training script also ran there, inside AWS's own container.
Why split the pipeline into six boxes if the jobs never chat? Because each step needs different libraries, and can fail and be rerun on its own. One job, one box is our reason for the split, not the definition of a microservice. And not everything runs in a box: tests, evaluation and the training launcher run straight on your laptop with uv.
Quick check: during a voice call under just up, how many containers are running? Two. The voice agent lives inside web.

## 13:56 — Six runners and a baton
Here is how the six jobs work together, without ever talking. Just run starts them one at a time, in order, and stops at the first failure.
Each runner wakes up, reads one folder of the bucket, writes the next folder, and exits, and its box is thrown away. Ingest fetches twenty-five sources, extract turns them into text, chunk cuts the text, validate writes a report, and K B sync hands the chunks to the knowledge base, which embeds them for a fee. Validate only warns; it writes to no folder of the bucket. And K B sync writes one small file back, describing the knowledge base, which retrieve reads later. The runners never touch each other. The bucket is the message bus.
Compose also knows an order: each job depends on the previous one finishing successfully. But just run switches that off, with dash dash no deps on every line. Nadir set it up that way in October, after the first approach raced. Our design document still says depends on keeps the order; in practice, the order is simply the order of the lines in the justfile. There is a second reason, and you can find it yourself.
Because Compose starts every dependency first. Ask K B sync for its status, and the chain walks back through validate, chunk, extract and ingest to data, and runs all five, writing to the bucket, before your status check even begins. Dash dash no deps means start only this one. On November twenty-third you added it to status and the other read-only recipes, because just status really had been re-running the pipeline first.

## 15:44 — The seating chart
All of this is written down in one file, the compose file. Think of it as a seating chart for boxes: which boxes exist, which image each uses, which settings and folders it gets, which doors it opens, and who waits for whom.
The blocks at the top that start with x are copy-paste stamps. One block of AWS settings is defined once and stamped onto all nine services; a few services take the stamp and then add a line of their own. On K B sync, for example, the stamp pastes the shared settings, then adds one more: the role the knowledge base uses.
Values are written like this: use the AWS profile from your shell or your dot env file, and if there is none, fall back to careonex team. A different form, with a question mark, refuses to start until you set a value. That form appears only in two optional extra files.
Here is one service in full. Retrieve: where to build it, what to call the image, its settings, two lent folders, one door, a health check, and the command.
And here is your workstream's requirement, no configuration, written in two characters. Every variable in the main file and the mock file, apart from your home folder, has a fallback, a colon and a dash. So a stranger needs no dot env file at all.

## 17:03 — Light switches
So how do nine services become two? Profiles. A profile is a light switch on a group of services. With no switch on, Compose sees two services, retrieve and web: the whole app. The pipeline switch adds the six jobs. The smoke switch adds the smoke test. The star turns everything on.
The rule is short. A service with a profile starts only when its switch is on, or when you name it on the command line. So the pipeline and the smoke test still exist, still build, and run when asked by name. They just never start by accident.
This is the change from the opening. Before November twenty-third there were no switches, so every card was lit. Your commit added them, and seven cards went dark. It also made just build turn both switches on, so the pipeline never runs from a stale image.
Quick check: you run the data service by name, with no profile switch on. Does it start? Yes. Naming a service on the command line starts it, whatever its profile.

## 18:05 — Doors, names and lent folders
Now the two running boxes and how you reach them. On a Mac, the containers live inside Docker Desktop's hidden machine, so a request to one two seven dot zero dot zero dot one, port eighty eighty, is most likely picked up by a Docker Desktop forwarder and carried inside, then through the publish rule to the container.
Inside, each server listens on every network card of its own apartment. The publish rule decides who outside can knock. It has three parts: the laptop's address, the laptop's door, and the container's door. Ours says only this laptop, so a stranger in the café bounces off. Zero dot zero dot zero dot zero inside the box does not open anything to the café. The publish rule does, and ours does not.
Names. Inside the Compose network, retrieve is a hostname, so web calls H T T P colon retrieve, port eighty eighty, and Docker's own phone book finds the address. Localhost inside web means web itself, where nothing listens on eighty eighty.
And folders. Two laptop folders are lent to the boxes. Your AWS sign-in, read and write so the token can refresh, and never baked into an image. And the data folder, where a callback request the agent saves lands straight on your disk.
Quick check: inside web, localhost port eighty eighty is refused. Inside retrieve, the health check calls the same address and it works. Why both? Localhost always means this container. Only retrieve's own server listens on eighty eighty.

## 19:43 — just up, second by second
Now press Enter on just up and watch about sixteen seconds. First, on the laptop itself, before Docker does anything: one free question to Amazon, who am I? If your sign-in has run out, just up stops right here and tells you to sign in.
Then Compose builds both images, which takes a moment when nothing changed, creates the private network, and starts retrieve, as the app user, with its two folders. Uvicorn starts listening on eighty eighty. Retrieve does not call AWS yet. It only makes its Amazon client when the first question arrives.
Here is the key idea. A health check is a tiny question Docker asks inside the box every five seconds: are you listening? For retrieve, it is a one-line Python request to its own health address. The first answer, five seconds in, is most likely already yes, and retrieve turns healthy.
Web was waiting for exactly that. Only once retrieve is healthy does web start, and its own check asks the bridge for its status page. That page answers whenever the bridge is listening. It also peeks at retrieve's door, but only to fill in one field. If retrieve died later, web would stay healthy, and that field would simply say false. Web waits for retrieve only once, at the start.
Dash dash wait means: do not give me my terminal back until every box says yes. Before your change, web had no health check, so dash dash wait returned as soon as the container started, and a browser test could race a page that was not listening yet. Now it returns with two addresses. And notice the lane that stayed dark the whole time: no call to AWS at all.
No contradiction. Healthy means listening, nothing more. It does not mean your sign-in is still valid, or that the knowledge base exists, or that Nova will answer. Those are checked at the first question, by design, so a health check never costs money and never fails because of a hiccup at Amazon. Sessions last eight hours: sign in again, and ask again.

## 21:57 — just demo: a dress rehearsal
Now your other recipe, just demo. It skips the sign-in check, and it lays a second file over the compose file, like a transparent sheet. Sheets stack, and the later sheet wins wherever they disagree. Two more sheets exist in the repository; episodes seven and eight open those.
Think of it as a dress rehearsal: the real stage, real lights, real actors, and two stand-ins for the stars who cost money. The sheet does three things. It turns on mock mode, it picks the fake voice provider, and it empties the list of lent folders.
Emptying that list is the first lock: your AWS sign-in never even enters the box. The second lock is in retrieve's code. In mock mode, any attempt to create an Amazon session raises an error instead. Two locks on the same door.
Defence in depth. The first lock keeps the credentials out. The second catches code that finds credentials some other way, or a sheet someone edits later. And the switch itself is set in exactly one file, so a stray line in someone's dot env can never turn just up into a demo.
Now press the call button. After half a second of any sound, the fake caller asks our question: what is the income limit for M L T S S in New Jersey? Then one real request travels from web to retrieve, by name, over the Compose network. Retrieve scores its fourteen bundled passages by shared words and sends back the top five. The fake answers with a short tone.
Everything except Nova and the knowledge base is real: the page, the bridge, the tool call, the H T T P request, both health checks, Docker itself. C I's system test runs exactly these two files. You checked it with no AWS profile and an empty home folder: healthy in about fifteen seconds. One small catch: with no data folder lent, a callback saved during a demo most likely disappears with the container.

## 24:07 — Recap and test yourself
One line of code changes one layer, then one image, then one container behind walls, behind a door on your laptop. Nine services, eight images, two by default, one service ever on AWS: retrieve, as a heavier deploy image. Our training script also ran there, inside AWS's own container. Two start. Neither costs a cent until someone asks a question, and with one extra sheet, nothing touches AWS at all.
Pause here and try these. The answers, and eight free exercises you can run on your own laptop, are in the notes.
That is deliverable two b: containerized, one command, no configuration. And it is yours.
