# CareOneX S2 E11 · One push: fourteen green checks, and what green proved

## 00:00 — The microphone that hears one thing
A robot opens a real browser, Chromium, and plugs a recording into its microphone. On the recording, a person asks: My mother lives in New Jersey. Does Medicaid pay for someone to come to the house to help her?
The page streams that sound over its voice line to our server. A moment later, the page prints the caller's question: What is the income limit for MLTSS in New Jersey? The test checks for exactly that sentence, and it passes.
Put the two side by side. They share two words, New Jersey, and nothing else. MLTSS is New Jersey Medicaid's long-term care program, so this is not a clever paraphrase.
Now feed it silence instead of the recording. One of our integration tests does exactly that, and the very same MLTSS question comes back. Medicaid in, or silence in: same question out, and the check is green. Is that a bug?
No, it is a design decision. In mock mode the voice is a fake provider, a ventriloquist's dummy. It counts sixteen thousand bytes of sound, half a second of audio, and then reads its scripted line. It never listens. Roughly the first half second of the recording is all that arrives before the script takes over.
Quick check. So what would make the page print a different question? Only editing the scripted question in the fake provider's file. No recording ever could.
Everything around that dummy is real: the page, the microphone code, the voice line, the bridge, the tool call, and the lookup over HTTP. By the end of this video, you will know, for every one of our fourteen checks, what is real and what is a stand-in, why there is no AWS anywhere in it, and what green can and cannot promise a teaching fellow.

## 01:47 — From tests.yml to ci.yml
This robot did not arrive in Milestone four from nothing. On October nineteenth, a tiny workflow file appeared, called tests dot yaml: thirty-six lines that ran seven services' unit tests on every push, offline. It already set fake AWS keys, the word testing, from day one.
The page's service joined the same day, making eight, and the reranker joined on November sixth, making nine by Milestone three.
Milestone four rebuilt it in one week. Lint rules arrived on November twenty-third, mock mode the same evening, and the first integration and browser test seeds came from Helen. On November twenty-sixth, the new file, ci dot yaml, replaced it, committed under your account, Conny: six jobs, fourteen checks, and a browser inside. The old file had one quirk worth remembering: it ran twice for every push to a pull request.

## 02:43 — A robot with a clean room
A workflow is a recipe GitHub follows when something happens. Ours wakes up for three things: any pull request, a push to main or to milestone four, and a button called run workflow.
Each job gets a brand new rented Linux machine, called a runner. Think of a hotel room: clean on arrival, wiped at checkout. Nothing from your laptop, and nothing from yesterday's run, can make a test pass by accident.
Watch one runner's life. It starts empty and checks out our code. It restores a saved cache of downloads, keyed on the lock file, and installs exactly what the lock file says, no more and no less. Then it runs the tests.
Its badge says contents, read. The token GitHub hands each run can read our code, but it cannot push, comment, or publish a release. And just is not installed on the runners, so each step names the just recipe it mirrors. Now notice the push that starts nothing: a push to a feature branch with no pull request.
Because every push to a branch with a pull request ran twice, once as a push and once as a pull request, doubling the minutes. Now a feature branch is checked through its pull request. So open a draft pull request on your first push.

## 04:10 — Lanes, and what survives a runner
Two small rules make the runs trustworthy. First, lanes. A new push to a pull request cancels that pull request's older run: there is no point finishing a test of code you have already replaced.
But every push to milestone four gets a lane of its own, so a merge's run is never cancelled, and the commit we submit always has a result. With one lane per branch, three quick merges could leave the middle one cancelled, with no result at all.
Second, what survives. When a job ends, its machine is destroyed. Only two things outlive it: the cache, which makes the next run faster, and the artifacts, the reports it leaves behind, kept for seven days.

## 04:52 — The job graph
Now the whole graph: six jobs, fourteen checks. Lint goes first, because it is cheap: twenty-one seconds. If the code fails these quick checks, there is no point renting more machines.
Then three lanes start at once. The unit job is one definition, copied nine times by a matrix, one copy per service. Each copy has its own check name, so a red check called unit voice tells you exactly where to look. And fail fast is off, so one red copy does not cancel the other eight.
Coverage waits for all nine unit copies. Integration runs alongside them. Build makes all eight images, and only if they all build does the system job start the app and open a browser.
Read the clock. The first run took three minutes and twenty seconds, and almost all of it is one chain: lint, build, system. That is one hundred ninety-two seconds; the other eight or so are machines starting up between jobs. The unit tests, all nine copies, are a side street.
Each job also has a timeout. GitHub would let a stuck job run for six hours; ours stop at five, ten or twenty minutes, because one hung job could burn the month's free minutes. A normal run costs about sixteen billed minutes, so the free plan's two thousand minutes last roughly one hundred twenty-five runs.
Count the checks: one lint, nine unit, one coverage, one integration, one build, one system. Fourteen checks are fourteen rented machines, and none of them can see another's disk.
Quick check. Why does the system job wait for build, while integration does not? Integration runs Python in one process, with no containers. The system job starts the Docker stack, which is pointless if an image does not build.

## 06:40 — Spell-checkers for code
First job, lint. Lint is a spell-checker for code. It reads without running anything, and flags things that are almost always bugs: an import you never use, a name that does not exist, two statements crammed onto one line.
Here are three real lines from our own code, before the clean-up. Ruff flags the unused import, the lambda given a name, and a variable called l, which looks like the digit one. The fixes are what you see dropping in.
Lint is not a formatter, which would rewrite spacing and quotes. We turned formatting off until Milestone five, because it would have rewritten one hundred fifty-nine of one hundred ninety-eight files and collided with every open branch. And it is not a type checker: nothing in CI checks our type hints.
The clean-up landed as one mechanical commit. A file called git blame ignore revs tells blame to skip that commit, so the real author of each line still shows.
ESLint does the same for the page's JavaScript, with just five rules that catch real bugs. On its first run it found one: a variable called args, assigned in handle tool and never used. Two more checks ride along. Every lock file must match its project file, and our three Compose variants must parse.
Quick check. Would ruff catch retrieve misspelled inside a URL string? No. That is text, not a name; lint checks names and structure, so a test has to catch it.

## 08:10 — Unit tests, the bottom of the pyramid
Next, unit tests: the bottom of the pyramid. A unit test checks one piece on the bench, with everything it calls replaced. Each service has its own folder of them, and its own environment.
CI runs them with one filter: everything not marked integration or system. Markers are labels on tests, and strict markers turns a misspelled label into an error, so a test cannot silently fall into the wrong level.
Here is the smallest one that matters: retrieve's key check, called as a plain function. No app, no HTTP. With no key configured, the door is open; the right key passes; a missing or wrong key gets a four oh one.
It proves the bouncer's rule. It does not prove that anyone actually sends the key. Remember that for part two.
And one number for a teaching fellow: six hundred fifty-three unit tests. CI's results file, the sheet it reads to count, shows six hundred fifty-four rows, because one skipped module gets a row of its own without being a test.

## 09:13 — Test doubles: fake, stub, swap
To test one piece, you replace its neighbours with stand-ins, called test doubles. Our rule is written in the testing doc: fake AWS, run everything else. There are three reasons: CI has no credentials, every real call costs money, and AWS's answers change.
A fake is a working toy. The moto library gives us an in-memory S3 that really stores what you put in it, and really lists it back.
A stub is an actor with a script. Botocore's Stubber holds a queue of the exact AWS calls you expect, with their exact parameters and canned replies, and it fails the test on anything else. That matters for kb-sync, because moto has no data sources and no ingestion jobs, exactly the calls kb-sync makes.
A swap replaces one function for one test. Pytest's monkeypatch pulls out the voice agent's lookup helper, in the voice library that runs inside web, and plugs in a function that returns one passage. When the test ends, the original snaps back.
And the AWS keys in CI are placeholders, the word testing, so a call that escapes a fake is refused by AWS instead of quietly using someone's real keys. Your turn. The kb-sync service creates a data source with chunking strategy none. Why would moto alone never catch a typo in that parameter?
Two reasons. Moto has no data sources at all, and even a fake that had them would happily store whatever we sent. A Stubber holds the expected parameters, and fails on any difference.

## 11:01 — Coverage, and what it cannot say
Coverage is the share of our lines that ran while the unit tests ran. Each service must stay at fifty percent or more, or its unit check turns red.
The kb-sync service was the only one under the bar, at about forty-one percent on milestone three. Queuing every AWS call with Stubber took it to one hundred percent.
Now the coverage job itself. It is the only job that never downloads our code. It just collects the nine reports the unit jobs left behind and prints one table, because jobs share nothing except what they upload.
And the honest reading. Eighty-six percent for retrieve means eighty-six percent of its lines ran. Not that they were checked: a test can run a line and assert nothing. And it is line coverage, not branch coverage, so an if that was always true still counts its line as covered.
Quick check. The coverage job is red, but every unit job is green. Is that possible? Only if a report went missing: the coverage job reads files, it does not run tests. The fifty percent gate lives in each unit job.
That is part one. Six hundred fifty-three unit tests, each checking one piece. None of them has ever seen two pieces talk.

## 12:19 — Integration: real pieces, fake cloud
Part two. Three grey boxes are left: integration, build, and system.
Unit tests fake the neighbours, so two services can each pass their own tests and still disagree about what travels between them. Integration tests put the real pieces in one room.
The test session starts our real retrieve app, the same FastAPI code that ran in the cloud in Milestone three, on a spare port, in a background thread. Then it points the voice agent's lookup code at it.
Four words deserve a gloss. Uvicorn is the program that makes a FastAPI app answer on a port. A free port is a numbered door that nobody else is using. A background thread is a second worker inside the same program, and daemon means it stops when the tests stop.
Nothing from your shell leaks in: no AWS profile, no key, no reranker. Real HTTP, real JSON, real validation, real key check. Only Bedrock is a stand-in, called FakeBedrock, and it keeps a diary of every search it was asked for.
The first test sends one lookup over a real socket, and one line lands in the diary. One precision: the bridge tests call the bridge directly, as a function, with no network. The hop that crosses a real socket is voice to retrieve.
Ten integration tests in all: four from voice to retrieve, five through the bridge, and one for the data pipeline on moto's S3. Together they run in under three seconds.

## 13:50 — Two names, one key; one question, two searches
Two facts for this scene. Retrieve keeps its key in one environment variable, and the voice agent sends it from a different one, in a header called x api key. The variable names differ on purpose; the header name and the value are the agreement.
This test runs both ends for real. First, the server has the key, but the client does not. The request bounces with a four oh one, and Bedrock's diary stays empty, so the refusal happened before we paid for a single search.
Then the client gets the same practice key, integration key, and the passage comes back.
Now the agreement itself. Each side's unit tests check that side against its own copy: the server's tests say, I want this header, and the client's tests say, I send that header.
We tried it. Rename the header in the client, update the client's own unit test to match, and both unit suites stay green. Only the integration tests go red: one sees retrieve's four oh one, and its typed path twin sees the bridge's five oh two, with the four oh one behind it.
And the diary counts searches. Naming a program like MLTSS adds a second, curated search, so one spoken MLTSS question costs two Bedrock searches, while a question that names no program costs one. A hidden cost became a number that a test checks.
Your turn. Both unit suites pass, yet retrieve answers every voice lookup with a four oh one. Which test catches it, and why can't the unit tests?
The integration test called the API key is sent and enforced, and its typed path twin. Each unit suite checks its own copy of the agreement; only a test that runs both ends together compares the copies.

## 15:46 — Eight images, no shelf
The build job answers one question: does every image in our compose file build from a clean clone?
It hands the compose file to Docker's buildx bake, which cooks all eight images in parallel. Each image gets its own drawer in GitHub's cache, so the eight do not overwrite each other. Eight images from nine services, because ingest reuses the data image.
One recipe stays uncooked: the image Milestone three actually deployed, retrieve with a trained model baked in. That one was built by hand.
And then, nothing. There is no login to a registry, no push, and no secret anywhere in the file. The images vanish with the runner. That is the line between CI and CD, and we will come back to it.
The system job then starts its own copy of the app with plain docker compose, exactly as you would with just demo. As far as we can tell, it rebuilds those two images without the build job's cache.
Quick check. After a green run, where is the retrieve image that CI built? Nowhere. It was thrown away with the runner.

## 16:53 — Mock mode, the dress rehearsal again
Mock means two different things, and both live in this episode. In a unit test, a stand-in swaps one function for one test. Mock mode is a switch for the whole app: the dress rehearsal from episode six, with a real stage, real lights, real actors, and two stand-ins for the stars who cost money.
Now follow one question along the whole chain, and watch where reality ends at each level. It has two edges, one on the speech side and one on the search side, and they move apart as we climb.
In a unit test the edges almost touch: even the network is swapped. In an integration test, reality runs from the voice agent's lookup to retrieve, over real HTTP, and both ends of the line, Nova and Bedrock, are stand-ins.
In the system test, reality reaches from a real browser through both containers, and still stops at the same two stand-ins. The live test, run by hand, is the only one that touches real Bedrock, and it skips every voice box.
Two things sit outside every band, always: Nova hearing a person's words, and Bedrock ranking the real index.
And mock mode has tripwires, not just conventions. Retrieve refuses to even create an AWS session in mock mode, and the bridge refuses to pair mock mode with a real voice provider.
Quick check. Which level is the only one where our real page JavaScript runs? The system tests.

## 18:23 — A robot hand on the mouse I
The system job is just demo plus a robot. It starts both containers with the mock sheet on top, and waits until each one reports healthy.
Before a single test, a guard asks the page: are you in mock mode? If not, the job fails on purpose. A system test that quietly ran the real stack would be a different, broken test.
Then Playwright, a library that drives a real browser from code, opens Chromium and plugs our recording into its microphone. It moves through the page the way you would: start the call, see connected, watch the lookup finish, read the transcript, open the sources, and end the call.
It finds every element by its data test I D, a name tag agreed with the frontend for tests, and never by a style class, so a redesign cannot break the tests. The voice line is a WebSocket: the phone line the page holds open to the bridge for the whole call.
The tests import nothing from our Python. They only know the address. And when one fails, CI keeps a screenshot and a trace.

## 19:28 — A robot hand on the mouse II
Some states the mock stack cannot produce on demand: a slow search, a broken search, a voice service that never answers. So the robot fakes them at the page's edge.
It can hold a request, and the spinner keeps spinning. It can forge a five oh two reply, and the error message appears. Or it can accept the WebSocket, and then say nothing at all.
And instead of waiting twenty seconds for the page to give up, it installs a fake clock and jumps it forward twenty-one seconds. Time itself becomes a test double, and the pill turns unavailable.
One test checks the other direction. A typed question posted from another website is refused with a four oh three, because the bridge serves only its own page.
Last, the guards that keep green honest. Locally, with no app running, these eleven tests skip, and tell you to start just demo. In CI, the same situation fails.
And pytest itself helps. Ask it for integration tests where there are none, and it exits with code five, which CI reads as red. Your turn: locally, the system tests skip without a mock app, but in CI they fail. Why?
A skip counts as green. In CI, an empty run would look like success while proving nothing. On your laptop, a skip with a reason is simply helpful.

## 20:56 — Reading a red run
One day your pull request will go red, so here is how to read it. This red run is drawn from our own experiment, the renamed header, replayed as a pull request. Click the red check, and the log names the failing test. The same just recipe reproduces it on your laptop.
For a browser test, download the failure artifact. It holds a screenshot, the containers' logs, and a trace you can replay step by step.
Every check has a laptop twin: just lint, just cov, just test integration, and just demo followed by just test system.

## 21:34 — What green cannot prove
So what do fourteen green checks prove? That our code paths fit together: the page, the bridge, the WebSocket, the tool call, the API's contract and its key, and every image in our compose file builds.
What they cannot prove is everything behind the two stand-ins. That Nova understands a real voice and really calls the tool. That Bedrock ranks the right passage first on the real index. That the real key and the real permissions work. And CI never builds the image we actually deployed, with the model inside.
Those were checked by people: the fifty-case validation run, the retrieval evaluation, the live test, a smoke run with real Nova that must call the tool, and screenshots from a real call.
And CI has no AWS keys on purpose. A secret in CI is readable by any pull request's code. Our logins are personal eight-hour sessions, and a robot identity would need an IAM change we are not allowed to make. And a test that costs money, and fails whenever AWS is slow, is a bad gate.
So whether a real voice question is heard is answered by people's runs, never by a green check. Your turn. Tonight someone empties the real Bedrock knowledge base. Which of the fourteen checks turn red?
None of them. CI never touches the real knowledge base: every search in CI is mock retrieve or FakeBedrock. The live test, or just reval, would catch it, run by hand.

## 23:14 — Where CD would go
CI is the robot that checks; CD is the robot that ships. After a green merge, it would build the deploy image with the model inside, log in to the registry, push the image, and tell ECS to roll it out. Those are exactly the lines someone typed by hand in Milestone three.
The robot cannot do them yet, because it has no AWS identity. Giving it one, an OIDC role that GitHub can wear for a few minutes, is an IAM change the team is not allowed to make. That is why it is on the Milestone five list.
One more thing is not known: whether GitHub actually blocks a red merge. The team asked Nadir to set required checks, and build must be on that list, because a skipped required check counts as passing. Nothing in the repository records that it happened, and one read-only call settles it.
Quick check. Your list said CI and CD. Which half do we have? CI. The build job builds and never pushes, and nothing deploys on merge.

## 24:17 — Recap and test yourself
Let's recap. One push rents fourteen clean computers, one for every check.
Lint reads. Unit tests check one piece with fakes around it. Integration checks pieces talking over real HTTP. Build proves eight images, and the system test drives a real browser through the whole app, with two stand-ins.
Fourteen checks, about three minutes, and no AWS, by design. Green means our pieces fit. It does not mean Nova heard a mother's question; people checked that. And the robot that would ship it is Milestone five.
On screen now are the small doc fixes, and your own files, each with a one-sentence answer for a teaching fellow. Pause here, and try the test yourself questions. Episode twelve shows how a teaching fellow will see all of this.
