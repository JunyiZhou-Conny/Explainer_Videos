# CareOneX S2 E3 · One question I: from your mouth to Nova. Where does the voice agent live, and what travels on the wire?

## 00:00 — Where is the voice agent?
Press Start voice conversation. A moment later the pill turns green: Connected. The page says: I'm listening. Something is listening to you. So where is it?
Ask Docker what is running. Two services: retrieve and web. Neither one is called voice.
There is a voice service in the Compose file, called voice smoke. But it hides behind a profile. When you run it, it plays one recorded question, writes a report, and exits. You renamed it in Milestone 4 so that nobody mistakes it for the live agent.
The answer is one line in web's pyproject.toml. It installs the voice folder as a library. So the voice agent runs inside web's one Python process, right next to the bridge that imports it.
Not a service, but a library inside one. We run two microservices, retrieve and web. The voice agent is not a third.
The same library has three hosts. Web, for calls from the browser. Voice smoke, for one test question. And the laptop command line, the way the team called Nova before the page existed.
Quick check: if the web container stops, does the voice agent keep running? No. It is inside web.
In this episode we follow your voice, 32 milliseconds at a time, from your microphone to Nova and back out of your speaker. And we read every message on the wire. The exact numbers come from mock mode: free, with no AWS. Nova's own side is read from our code, and where we haven't watched it live, the tag says so.

## 01:35 — Three counters behind one door
Step through door 8765 into web. Behind it is the bridge: a small Fast API app of 343 lines. Fast API turns a decorated Python function into a web address, called a route. Think of each route as a counter behind the door.
Counter one hands out files. A get request for slash returns the page itself, index dot HTML, with a note on it: no store, never reuse an old copy. Everything else, the script, the audio worklet and the style sheet, comes from slash static.
Counter two answers letters. API status tells the page whether the bridge is ready. API ask takes a question typed in writing. One letter in, one reply out, and the window shuts.
Counter three is different. The WebSocket at slash W S slash voice is a phone line. It plugs in when the call starts and stays plugged in for the whole call. Either side may talk at any moment. Two kinds of thing travel on it: text frames, which are small JSON notes, and binary frames, which are raw sound.
Why does a call need a phone line, and not letters? Because sound flows both ways at once, for minutes, and surprises arrive in the middle: a tool started, or the caller interrupted.
The page never talks to retrieve or to Nova itself. It only visits these three counters, all behind one door. Marco built this page and its bridge on 19 October: 206 lines then, 343 now.
Quick check: which counter does the page visit first? Counter one. Before anything else, it needs the page itself.

## 03:16 — The page loads
Here is the whole frontend. An 87-line HTML page, a 317-line script, a 37-line audio worklet, and 51 lines of style. Plain HTML and JavaScript, with no React, no build step, and not even a package file. A framework is a road we did not take. Still, CI lints these exact files with ESLint, fetched on the fly.
And the backend? The word has three meanings here. In web development, it is everything behind the browser: the bridge, the voice library, and retrieve. In the team's docs, a backend is a voice provider, like Nova, and we'll call that a phone line. And in your question, the backend meant retrieve, which is episode 4.
The script runs top to bottom. It wires up the buttons, then sends one letter to counter two: API status. In mock mode the reply says the provider is the scripted fake, mock is true, and the knowledge mode is rag. The page turns those fields into what you see: the mock badge, the provider line, and Knowledge search connected.
How does the bridge know retrieve is running? It knocks on retrieve's port and waits at most 350 milliseconds. Its comment says it well: a configured address is not evidence that the service is running. With real Nova, the reply names Amazon Nova 2.5 Sonic, and the badge stays hidden. That badge is yours, from Milestone 4: a TF can tell mock from real at a glance.
This same status letter is web's health check: Compose asks it every five seconds. It makes no AWS call. And notice the microphone: it hasn't been touched yet.
Quick check: does loading the page cost anything on AWS? No. The status check only knocks on retrieve's door.

## 05:08 — Your microphone becomes numbers
Now press Start. Sound is moving air pressure. A microphone measures it thousands of times a second, and that is the sample rate. The browser hands us those measurements as decimals between minus one and one, usually 48,000 a second.
Nova wants something else: 16,000 a second, as whole numbers in 16 bits, on one channel. Someone has to convert, every moment of the call.
That someone is the audio worklet: a tiny program on the browser's audio thread. A thread is one worker inside a program, and the browser gives sound its own worker, so the page can't make it stutter. The worklet receives the samples in trays of 128.
At 48 kilohertz, the step is exactly three, so it simply keeps one value in three. On a 44.1 kilohertz mic, the moments it wants fall between two samples. So it draws a straight line between the two neighbours and reads the value off the line. That is resampling.
Each kept value is stamped into a 16-bit whole number, from about minus 32,000 to plus 32,000. Then 512 of them fill one crate: 1,024 bytes, or 32 milliseconds of your voice. The worklet hands the crate to the page without copying it.
Then app dot J S sends it as one binary frame, but only if four lamps are lit. The call is alive, ready has arrived, the socket is open, and less than 500,000 bytes are still waiting, about 15 seconds of audio. Otherwise the crate is dropped, not saved. Our design doc says frames are held back, but the code drops them.
One odd part of the audio graph: the worklet feeds a volume knob turned to zero, and then the speakers. The worklet only runs while it is connected toward an output, and zero volume keeps you from hearing yourself. That reason is our inference. Also note that the browser's echo cancellation is switched on: remember it for barge-in. And the worklet is still, byte for byte, Marco's original from 19 October.
Now read the meter. Sixteen thousand samples a second at 512 per crate makes 31.25 crates a second. That is 32,000 bytes a second, going up the line.
Pause and think. You stop talking. How many bytes a second leave your laptop now?
Still about 32,000. Silence is streamed too, and that is how Nova hears that you have stopped. And Nova bills input for the whole session, silence included.

## 07:55 — Opening the line
Here is what Start does, step by step. First, the page asks the bridge: is anyone home? If not, it stops right there, with an error and no microphone prompt, so nobody grants the microphone to a server that isn't there. Only then does it ask for your mic.
Next, the pill turns amber, Connecting, and the page opens the WebSocket to slash W S slash voice. At the same moment, it starts a 20-second stopwatch.
A WebSocket starts life as an ordinary HTTP request that asks to switch protocols. The bouncer checks the Origin, as in episode 1, and the answer is 101: the line is open.
Then the bridge builds the voice session, sends a status note, and starts the provider. When the provider is up, it sends ready. The page stops the stopwatch, lights the last lamp, and says I'm listening.
In mock mode, all of this takes 23 milliseconds. With Nova, the code's own comment says one to three seconds. Now look at ready closely. It carries the provider and two sample rates. The fake says its output is 16,000 a second. Nova would say 24,000.
So ready is a contract. It tells the page the one thing it must not assume: the rate of the reply. The same page plays Nova, the fake, or OpenAI correctly, because it reads that number.
And the stopwatch? A stuck provider used to leave the page on Connecting forever. Marco's 20-second timer, from late November, turns that silence into a clear error.
How is a reply played? Each binary frame becomes a small audio buffer made at the output rate. It is scheduled exactly where the previous one ends: back to back, with no gaps and no clicks. The first one goes 55 milliseconds into the future, so it is never scheduled in the past, and that reason is our inference. While buffers sit on the clock, the orb pulses: Speaking.
Pause and think. Suppose the page hard-coded 24,000, and you run the mock demo. What does its beep sound like?
Faster and higher. The fake sends 16,000 samples a second. Played at 24,000, its beep of 0.6 seconds at 440 hertz lasts 0.4 seconds at 660 hertz, about seven semitones up. That is why ready carries the rate.
Quick check: what does the page do with knowledge mode from ready? Nothing. The ready handler only uses the provider name and the output rate.

## 10:39 — States the TF will click
All of this shows up as states. The page is a small state machine: it is always in exactly one state, and every click or message moves it. Ready. Preparing your microphone. Connecting. Listening, which flips to Speaking while a reply plays, or to Muted. And finally, Conversation ended.
Seven red arrows lead to one box: Unavailable. The bridge is down at Start. The microphone is blocked or missing. No ready within 20 seconds. An error message from the bridge. A socket error. The line closes before ready. Or it closes abnormally after ready. The Unavailable state is Marco's, from his first page, and Milestone 4 made every exit say something specific.
Your commit made provider errors reach the page, including an expired SSO login, which Python raises as a system exit. One subtlety: if the bridge dies mid-call, the browser may report a socket error first. Then the page says the local voice server is unavailable, not that the call was interrupted. That depends on how the line closes, and exercise 7 settles it.
Now the robot's view. Eighteen elements wear name tags called data test I Ds. A test finds the Start button by its tag, a name that doesn't change when the design does. The system tests drive a real Chromium with a fake microphone that plays a recorded file, and episode 11 shows them in full.
One test is lovely. It installs a fake clock, fakes a WebSocket that accepts and never speaks, presses Start, and fast-forwards 21 seconds in an instant. The error box appears. That is how CI tests a 20-second timer without waiting 20 seconds.
This is Milestone 4's frontend deliverable, and everything is done except the short real-voice recording. Here are two questions the TF may ask. Where is the voice agent? A Python library inside the web container. How does the page talk to it? One WebSocket: audio frames up, audio and JSON notes down.
Quick check: your SSO login expired an hour ago, and you press Start. Which red arrow do you take? Usually the error message, Could not connect to the voice provider, because the bridge now catches that exit.
The page has done its part. Every 32 milliseconds, a frame goes into web. What happens to it in there?

## 13:10 — Brain vs phone line
Through door 8765, counter three. The bridge hands every frame to one Python object, and that object is shaped like this: one brain, many phone lines. The brain is Voice Session. It owns everything that must be the same whichever model answers: the transcript, the list of tool calls, the audio queue, the barge-in flag, the intake rules, the language, and how to close safely.
A phone line, or transport, only knows how to talk to one company's model. It must provide five things: start, open the audio, send audio, send a tool result, and hang up. Python's abstract base class is the template that refuses to build a phone line with a missing socket.
The lines live in a registry: a phone book, looked up by name from an environment variable, and the default is Nova. A module is imported only when its row is chosen, so the OpenAI library is never loaded for a Nova call.
Why several lines? OpenAI and Eleven Labs are there for comparisons: the same prompt and the same tools, and only the model changes. But the line that matters for Milestone 4 is your fake one. It has no model at all, and its question and its beep are scripted. Yet its lookup is a real HTTP call to retrieve.
Pause and think. CI has no AWS credentials. How can a robot still click through a whole voice call?
The registry swaps in the fake phone line. Everything above it, the bridge, the brain, the tools and the real lookup, stays real. And a guard makes sure that mock mode can never dial a real provider.
One difference between hosts. The laptop command line checks credentials before dialling. The bridge skips that on purpose, because SSO users have an AWS config file but no credentials file. The real check happens when Nova starts.
You built this split on 18 October, in two commits. The first made the registry. The second pulled the brain out of the Nova phone line: the Nova file shrank from 635 lines to 263, and the new Voice Session file was born at 476.
Quick check: the browser always sends 16 kilohertz. What does the bridge do for OpenAI, which wants 24? It resamples each frame first. For Nova and the fake, it doesn't need to.

## 15:46 — Russian dolls: Nova's events
Before the first event come the credentials. The usual AWS library, boto 3, sends a request and reads a reply. Nova Sonic needs a line that both sides talk on at once, so AWS ships a separate, still experimental package for it. That package only reads keys from environment variables, so a short credentials module copies your SSO session's keys there. If your session has expired, it tells you to log in again.
Then the line opens: one long-lived, two-way stream from web to Bedrock, model Nova 2.5 Sonic. On it travel small JSON messages called events. Like a radio protocol, every event says which conversation and which part it belongs to.
The events nest like Russian dolls. A session holds a prompt, and a prompt holds content blocks. We open the session with its settings: max tokens of 256 keeps replies short, and endpointing medium sets how long a pause counts as you're done.
Next we declare the prompt: text and audio out, at 24 kilohertz, in the voice called Matthew, with four tools that Nova may call.
Then the system prompt goes in as one closed block: 7,944 characters of instructions.
Then we open one user audio block, and we never close it until hang-up. Every 32-millisecond frame becomes an audio input event. JSON can't carry raw bytes, so they are written out as base 64 text.
Quick check: 1,024 bytes of your voice go into the WebSocket. How many bytes leave web toward Nova? About 1,519. Base 64 makes the bytes a third bigger, and the JSON wrapper adds the rest. That is about 47 kilobytes a second, instead of 32.
Nova answers on the same line. First, what it heard you say. Then what it is about to say: we record that speculative copy, so the bubble appears as the voice starts. Then the audio itself. And sometimes, a request to run a tool, and that door leads to episode 4.
Notice what our code does not do. There is no speech recognition, no reasoning, and no voice in it. Nova does all three. We move bytes, and we keep rules.
At hang-up, the dolls close from the inside out: the audio block, then the prompt, then the session.
Quick check: does Nova ever see our browser? No. Nova sees one stream from the web container. The browser's line ends at the bridge.

## 18:22 — Two loops and a poll
Back inside web, the bridge runs a few jobs at once. The main one receives your frames. Each frame is checked: not empty, not too big, and an even number of bytes, because every sample takes two. Then it goes to the session's send audio. A stop note ends the loop.
All of these jobs share one worker. That is async I O: one cook watching several pots. The second job is stream speech. It waits at the audio queue, at most 70 milliseconds at a time, and the moment a crate of reply drops in, it carries it straight out to the WebSocket.
The third job is stream updates: a lighthouse that sweeps every 120 milliseconds. Each sweep reads three Python lists, the transcripts, the tool calls and the intake details, and sends a note for anything new or changed.
The fourth job belongs to the voice package: the Nova reader, started when the session starts. It reads every event Nova sends. Audio is decoded from base 64 and dropped into the queue. Text is appended to the transcript list. A tool request starts a small tool task. Four cooks, one kitchen.
Now the important absence. The voice package never calls the bridge. It only appends to lists and puts crates on a queue, and the bridge polls. That is why the same voice code runs in the laptop command line, the smoke test and the browser, without ever knowing what a WebSocket is.
Two jobs write to one socket, so a lock acts as a turnstile. A JSON note and an audio frame are never written at the same moment.
Pause and think. A lookup starts and finishes between two sweeps. What does the page see?
Only finished. A poll can miss the middle of a story. That is why the page creates a tool line from whichever update arrives first, and why the fake pauses 0.4 seconds inside its lookup.
Here is the real mock call, slowed down. At 0.63 seconds, one sweep carries your transcript and the tool running. At 0.92, six crates of beep go out. Only at 0.99 does the next sweep carry the answer text and tool finished. The audio overtook the note, because it doesn't wait for the lighthouse.
Quick check: in a real Nova call, will the source cards beat the voice? Probably yes. Nova must first receive the tool result and then generate speech, so the next sweep usually shows the sources first. That is our inference, and episode 4 opens right there.

## 21:07 — Talking over each other
Callers interrupt. An interruption has to be handled at both ends, because Nova makes speech faster than real time. By the time you cut in, seconds of reply may already sit in the queue in web and on the browser's clock.
Hop one. You speak over Nova. Remember that the user audio block never closed, so Nova is always listening. It notices you, and stops generating on its side.
Hop two. Nova says so on the stream, with an interrupted marker, or with a content end whose stop reason is interrupted. The Nova reader turns either one into a call to handle barge in.
Hop three. The brain sets a flag. Within 70 milliseconds, stream speech sees it, tips the whole audio queue into the bin, clears the flag, and sends the page an interrupt note.
Hop four. In the browser, clear playback stops every buffer already laid on the clock, and resets it, so the next reply starts fresh with its 55-millisecond lead.
Pause and think. On a barge-in, who stops the speech: Nova, or us?
Both. Nova stops making it, and we throw away what it already made: once in the bridge, and once in the browser. A unit test pins the queue drain.
One more thing. Why doesn't the assistant hear itself through your speakers? In the browser, echo cancellation is on. The laptop command line has no browser, so it has its own echo gate, and the exercises tell that story.
Quick check: you mute the microphone. Does Nova still receive frames? Probably yes. A muted track feeds the worklet silence, so silent frames keep flowing. That one is our inference, until we count them.

## 23:00 — Ending a call, and the 8-minute wall
Ending is a small protocol too. You press End call. The page sends a stop note, closes the socket, releases the microphone, closes its audio clock, and says Conversation ended.
The bridge leaves its receive loop, cancels its two jobs, and asks the session to close. Here is the one subtle rule, and it is kindness to data. If a caller hangs up a second after confirming their callback number, the save may still be running. So close waits up to four seconds for running tools.
Then the phone line hangs up, and the dolls close from the inside out.
Now the wall. The team's notes say a Nova session lasts about eight minutes, and that a forgotten open stream costs under 20 cents. Those notes were written for the older Nova 2 Sonic, and whether 2.5 costs the same isn't in the repo.
Nothing in our code handles the cap. There is no timer, no reconnect, and no renewal. What probably happens is this: Bedrock ends the stream, our reader logs an error and stops, the next sweep notices, and the page says the voice service stopped. That is our inference. One long, silent, real call would settle it, for under 20 cents.
Quick check: you close the tab mid-call. Does the Nova stream stay open? No. The page closes the socket as it unloads, the bridge sees the disconnect, and its cleanup hangs up.

## 24:25 — Recap and test yourself
Here is the whole call again, in twenty seconds. Numbers from the microphone. Crates on a held line. A bridge that forwards and polls. A brain with interchangeable phone lines. And Russian-doll events to Nova, and back.
Who decides what? The page decides when to send a frame, when to give up, and when to play each chunk. The bridge decides who may connect, which frames are valid, and how often to look for news. The voice package decides the provider, the prompt and the tools, and the rules. Nova decides when you've finished speaking, what to say, when to call a tool, and when you interrupted.
On the journey strip, we have lit the first eight stages, from Start to Nova's tool request, and the last two: the spoken reply and the hang-up. The middle, from the tool call to retrieve and back, is episode 4.
And here is every message on the wire. Going up: binary audio, and stop. Coming down: status, ready, binary audio, transcripts, tool updates, intake state, interrupt, and error. Each one has a job on the page.
Three conversations make one call. The browser and the bridge talk on a WebSocket. The bridge and Nova talk on one two-way stream. And the voice package calls retrieve with one HTTP request per lookup. That thin arrow is next time.
Test yourself. Where does the voice agent run, and which line of configuration puts it there? The answers, and seven more questions, are in the exercises. The voice agent is a library inside web. See you in episode 4, at the moment Nova says: let me check.
