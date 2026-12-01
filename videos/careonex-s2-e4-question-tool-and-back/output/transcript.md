# CareOneX S2 E4 · One question II: the tool call, retrieve and the way back. Who decides what you hear?

## 00:00 — Sources before speech
You ask: What is the income limit for MLTSS in New Jersey? A small spinner says: Checking program information. Then five source cards slide into the page. The first one reads: income limit 2026, 2,982 dollars per month. The second one is about a different program, JACC. Hold on to that. Only after the cards are in place does the voice begin.
The page shows the evidence before the speaker says it. Is the page reading the future?
No. Three lines of the voice session explain it. When the tool's answer comes back, our code first writes it into the call record. Only then does it send it to Nova. The bridge glances at that record every 120 milliseconds, and forwards anything new to the page. Nova, meanwhile, still has to read about eight kilobytes of passages and generate speech. The page isn't early. Nova is busy.
Written down first, said out loud second. And here is the proof that this is a race, not a promise. In mock mode, episode 3 measured the beep arriving about 65 milliseconds before the cards, because the fake has no model to wait for. Same code, different winner.
In this episode we follow the moment Nova says: let me check. Out of the stream, across one HTTP request, through nine stops in retrieve and two searches in AWS, and back. Along the way we meet the rules our code refuses to leave to the model. At the end, the whole journey fits on one strip of nineteen stages, and only a few of them cost money.
One rule for the whole episode. Exact numbers come from runs on a laptop with Bedrock faked. Where we haven't watched the real thing, the tag says so.

## 01:49 — "Let me check" is an event
First, what Nova was given. When the line opens, our code hands Nova a menu of four tools: lookup program info, intake next question, save intake, and set conversation language. The system prompt adds a rule called RAG on demand: call the lookup for a complete, specific factual question, and not for greetings.
Notice what is missing. No line of our code forces a lookup. Whether Nova looks something up, and with which arguments, is Nova's choice, steered only by the prompt and the tool's description. That is why the smoke test has a flag called expect tool: it checks afterwards that a lookup really happened.
Now Nova wants a fact. Predict before we look: who opens the network connection? Nova, AWS, or our web container?
Our web container. Nova doesn't call anything. It asks, by name, on the line we opened: a tool use event with the tool's name, a ticket number called the tool use I D, and its arguments as a JSON string. Nova never learns that there is a retrieve service, a port, or an HTTP request.
Our session writes the request down. A record card goes on a board: the tool's name, the ticket, the input, the time, and result sent, false. Then it starts a separate asyncio task for the job, so audio keeps flowing both ways while the lookup runs.
The task hands the slow, blocking part, the HTTP call, to a helper thread. Why bother? Remember the one cook from episode 3. If he made the phone call himself, the audio conveyor would stop for about a second, and Nova would hear silence. So the cook hands the phone to a runner, and keeps stirring.
Quick check: while the lookup runs, does your microphone audio still reach Nova? Yes. The tool has its own task, and the stream never waits.
Now two lookups at once: a slow one, then a fast one. The fast runner comes back first. Each answer goes back to Nova stamped with its own ticket number, and that has been true since the very first day.
What Caroline fixed on October 8 was our own notebook. Before that, each answer was written onto the newest record card. With two overlapping lookups, the slow answer overwrote the fast call's card, and the slow call showed nothing, on the page or in the smoke report. Now each answer goes onto the card found by its ticket, and a test pins it: overlapping tool calls keep their own outputs.
Last, the bridge's lighthouse sweeps the board. It sees a record with no output yet, and sends: tool, running. The page shows the spinner: Checking program information.

## 04:40 — Building the question
Nova's arguments arrive as four values: the question, the program, MLTSS, the age, 74, and the county, Monmouth. The model gives arguments. Our code decides what actually reaches the search.
A function called build lookup query glues the age and the county onto the question, as a short tail in brackets: person aged 74, Monmouth County. The program goes into its own slot. It will become a filter in retrieve.
Quick check: why is the age glued into the text, instead of sent as a filter? Because there is no age label on the shelves. S3 Vectors filters only match exact labels, but text can still steer the search.
Now the trap. Sometimes the model passes the state as the county: New Jersey. The tool's description says never do that, and the code enforces it anyway. A function called normalize county accepts only real county names, and for New Jersey it returns nothing. So no county is glued on. Instead, one line is added to the guidance note: New Jersey is not a county, so ask which county, if it matters.
This is not a rare case. The fixture question in our own smoke test literally says: My mother lives in New Jersey.
Counties also turn up on the intake side, misheard. The caller says something that sounds like mom mouth. A helper suggests Monmouth, but the answer is a question: Did you mean Monmouth County? A phonetic guess is never an accepted county until the caller confirms it.
One more detail. Build lookup query was pulled out into its own function on November 6, so that the evaluation code sends exactly the same query as the voice tool. Test queries are production queries.

## 06:29 — The request, literally
The tool itself is one function, lookup program info sync, running on that helper thread. It builds a small JSON body: the glued question, five passages wanted, the search mode, baseline, and the program, if Nova named one.
Then it makes one POST with U R L lib, Python's own built in HTTP client. No framework. Here is the request as it arrived in our scratch run. The request line: POST slash retrieve. A content type of JSON. A body of 155 bytes. And a user agent that simply says Python U R L lib.
The address is retrieve, port 8080. Retrieve is a Compose service name, the same name lookup you met in episode 1. Inside the web container, Compose turns that name into the retrieve container.
Quick check: inside web, what would localhost 8080 reach? Web itself, where nothing listens on 8080.
There is an empty slot for one more header: the x API key. The voice tool adds it only when a key variable is set. Helen added that on November 11, for Milestone 3, when retrieve ran in the cloud. In just up, it is never set.
A stopwatch rides on the arrow: twelve seconds. That is the longest the tool waits before it gives up and says so. Why only one search mode, with no extras? A comment in the code says a single lookup already takes about 1.2 seconds, against a target of one second per turn. So the default is baseline, and the slower feedback mode is opt in.
Now a fair question. In episode 3, the voice agent turned out to be a library inside web. So why is retrieve a separate service, reached over HTTP? Three reasons. First, more than one caller uses the same door: this voice tool, and the typed question box we'll meet later. Second, retrieve carries the AWS libraries and the reranker, so web doesn't have to. Third, in Milestone 3, retrieve alone moved to the cloud, while the voice stayed on the laptop. Same request, different address.
The evaluation scripts don't even use the door. They import the same retrieve code as a library.

## 08:44 — Retrieve's nine stops
Behind door 8080, retrieve is a small Fast API program, and its real work is one function. First, the counters behind the door. Slash, and slash health, just say: I'm alive. Slash retrieve searches. Slash rerank re-orders passages you hand it, and answers 503 when reranking is off, as it is in just up. Slash corpus lists the documents in S3.
Three of them need the key: retrieve, rerank and corpus. Two of them can cost money, because they call AWS: retrieve asks Bedrock, and corpus reads S3.
Now follow our request through nine stops. Fast API runs two checks before our code even starts. Stop one is the key, written as a Fast API dependency: a bouncer at the door. With no key set, as on your laptop, he waves everyone through, and the startup log says so. With a key set, a wrong header gets a 401, and the Bedrock counter stays at zero.
Stop two is the form. The body must fit a typed model: a query of 2 to 1,000 characters, top K from 1 to 20, and one of four search modes. A query of one letter bounces with Fast API's own 422. Both refusals happen before anything costs money.
Above stop two there is a side door: where is the library? Retrieve reads the knowledge base I D from an environment variable. If that isn't set, it reads a small note in the team's S3 bucket, which the sync pipeline wrote. To name that bucket, it first asks STS, AWS's who am I desk, for the account number. That happens once, on the first lookup, and then it is remembered. So no I D lives in the code. If neither works, retrieve answers 503.
In mock mode, this is where the request is diverted. You shipped that switch in November: a fake box with fourteen passages answers, and every stop after this one is skipped.
Stop three is the filter. S3 Vectors can only match labels exactly, so friendly names go through an alias table. MLTSS becomes two exact labels: the program itself, and All DoAS programs, the shared program guide. An unknown name means no filter, never no results.
Stop four asks Bedrock. Not for five passages, but for ten. Shortlist ten, keep five, because the next stops may remove some. Bedrock embeds the question and finds the nearest chunks. You know that part from season 1, so we won't teach it again.
Pause and predict. This lookup names MLTSS. How many Bedrock searches will it make?
Two. Meet the curated summary: a document the team wrote itself, the 2026 program limits, checked line by line. Nadir added it on October 4, and its figures were reviewed on October 19. Its MLTSS line reads: income limit 2026, 2,982 dollars per month for a single applicant.
Since October 19 it gets a search of its own. Similarity alone had once ranked its JACC section below the JACC web page, which carried a different figure: 1,156 dollars, against the reviewed figure of up to about 1,090. So whenever the program, or the question itself, names a program with a reviewed section, retrieve runs a curated search in parallel.
Watch the two arrows leave at the same instant. In our scratch run, each fake search took 300 milliseconds, and the whole voice tool took 334 milliseconds, not 600. Both run at once, so a lookup takes about as long as the slower search, not the sum.
Two Bedrock calls for one lookup, though our API doc says one. And two traps hide the second one. The answer's latency field reads 300, because it times only the main search. And the log line says searches equals 1, because it counts query variants, not calls.
The place where this hidden cost became a visible number is your integration test, from November 26. It asserts exactly two Bedrock calls.
Quick check: which of the five counters call AWS? Slash retrieve and slash corpus. The first time, each also asks STS who we are, to find the team's bucket. The other three never do. And stops five to nine are ours alone.

## 13:24 — Our rules, not Bedrock's
Bedrock decided one thing: which chunks sit near the question. Everything after that is the team's written policy. These cards are toys, chosen to show each rule firing. In a real lookup, some rules may not fire at all.
Stop five: tables. The state publishes a side by side table that lists three programs in one row, far from their figures. If the columns shift during extraction, JACC can line up with the MLTSS income figure, and Nova would quote the wrong program's limit. So a table row the pipeline could not verify is never delivered. Our toy row is struck out.
Stop six: prefer the latest. Cards that state a dollar figure are grouped by program. Within MLTSS, the 2026 figure sets the bar, and the 2025 figure slides into a tray called superseded. Withheld, not deleted: it is still in the index, and the answer lists it, so you can see what was hidden.
Only cards with figures compete. A line like apply at your county office on aging has no dollar sign, so it is never withheld, whatever its date.
Quick check: the only figure the state has published is from 2025. Is it withheld? No. Only an older figure, for a program that also has a newer one.
Stop seven is the reranker, a fine-tuned model that would re-order the survivors. On your laptop it is off, although the design doc says otherwise. It ran in the Milestone 3 deployment, and episodes 7 and 9 show where.
Stop eight: the pin. The reviewed sections from the curated search go on top, and the duplicate copy already in the pool fades. And here is the answer to the second card in our hook. Why JACC, for an MLTSS question? Because the voice tool glued Monmouth County onto the question, and the word county is itself a curated alias. So the JACC section is pinned too. Whether that is intended is an open question for the team.
Stop nine: the cut. Exactly five go through.
That is the end of part one. Five cards leave retrieve in this order. Predict the order Nova hears: the same, reversed, or something else?

## 15:49 — The answer JSON
Part two. Retrieve's answer flies back up to web, with a 200. Unfold it, and this is the whole answer, the same shape on every road. The query, the filter, top K, the passages, each with its text, score, title, program and date, and a few diagnostics at the end. The API doc's compatibility section lists the fields the voice side relies on.
One field names our knowledge base. It must never be shown, so every real capture deletes it first.
There are two latency numbers, because the search and the rerank are timed separately, so a dashboard can tell which one is slow. That's episode 10. And remember: the first one times only the main search. Its timer stops before the curated search is collected, so it can understate the whole request.
Here is an answer the deployed service gave in Milestone 3. The reranker ran: the 2,982 dollar passage has a rerank score of 3.9. The curated passage above it has none.
Quick check: why is the rerank score empty on the first passage? Because it is the pinned curated summary, added after the rerank.
In mock mode the shape stays, but the search is skipped, so a few diagnostics look different. The knowledge base is called mock, the latency is zero, and the list of queries used is empty.

## 17:11 — Speakable, sorted, with a sticky note
Retrieve's JSON is written for programs. Nova reads aloud whatever it is given. So the voice side shapes the passages first, in three moves.
Move one: clean. Blank cards and duplicates are binned, and at most six are kept. That's one more than we asked for, and harmless.
Move two: make it speakable. Markdown is stripped, so Nova doesn't say asterisk asterisk. A table becomes one sentence per row, with each value labelled by its column: JACC, age 60 plus, income limit 2026, 4,855 dollars a month. And publisher names are dropped from titles, because Nova once announced the agency as the one who decides.
Move three is the surprise: sort. With the reranker off, the voice side re-sorts the cards by effective date, newest first. Bedrock's relevance order is replaced. Watch: the County Offices on Aging page, dated August, jumps over the MLTSS guidance from April, the passage that holds the 2,982 dollar figure.
Then the two pinned, reviewed cards are lifted to the front. So, the answer to the puzzle from part one: something else. Newest date first, with the reviewed summary in front.
This rule dates from the very first day, October 4, meant to prefer the latest. Since November 11, when the reranker has run, its order is kept instead.
Why two prefer the latest rules, in two services? They answer different questions. Retrieve's rule decides which figures survive. The voice rule decides the reading order. Both were written before there was a reranker whose order was worth keeping. Does newest first hurt answers when the reranker is off? Nobody has measured it. That's a job for the evaluation folder, and maybe for you.
Last, a sticky note is clipped on top: the guidance, about 2,400 characters. It carries instructions for this one answer. Keep it to one or two short sentences. Use the passage marked preferred, otherwise the latest year, and say the year. Never say not eligible: say who decides, and offer the callback.
The note rides with the evidence, because the system prompt is far away, and this note arrives exactly when the answer is composed. Its last line is added by code: caller facts to check against, person aged 74, Monmouth County.
Quick check: if the reranker were on, would the County Offices card still jump ahead? No. When the rerank was used, the voice side keeps its order, and only lifts the reviewed summary to the front.

## 19:51 — Three events back to Nova
Now the answer goes back to Nova, on the same line, as a short bracket of its own. Three events. Content start opens a tool block and names the ticket: the same tool use I D from the claim ticket. Tool result carries the answer. Content end closes it.
Zoom into the tool result. Its content field is a string: the whole result, written as JSON, inside JSON. A letter folded inside an envelope. With real length I Ds, the three events weigh about 350 bytes, about 8,100, and 136.
Quick check: why is the result a string, and not a nested object? Because in Nova's event format, content is text. Our JSON travels as text inside it.
Then two things happen in parallel. The bridge's next tick carries the record to the page, as source cards. And Nova reads eight kilobytes and starts composing speech. That's the hook, seen from the inside.
One more flag: result sent. Our session marks the call delivered only if all three events went out on an open stream. A stream can close mid call, and a fluent answer is not proof that the tool worked.

## 21:05 — When things fail
What if something breaks? Six common failures all lead to the same honest sentence: I could not verify that right now. Never a figure from memory.
No retrieve address configured. Retrieve not running, so the connection is refused. Too slow, so it times out after twelve seconds. A wrong key, a 401. AWS refusing, a 502. Or simply nothing found: a 200 with zero passages.
Each road carries its own error string, but the model gets the same guidance: say you could not verify it, don't fill the gap, and don't promise a follow up unless a callback was really saved. The page says it plainly too: nothing here is verified.
Quick check: retrieve answers 200, with zero passages. Can Nova answer from memory? No. The empty answer carries the same could not verify guidance.
One honest exception. If the connection drops after retrieve has started answering, the voice path doesn't catch it. No tool result is sent, and the page's spinner stays on running. We read that in the code but haven't run it, so it is tagged inferred.
Now follow one failure all the way. Bedrock says: too many requests. Its error message contains an ARN, AWS's full address for a resource, and that address contains our twelve digit account number.
Retrieve's server log gets the whole exception. The caller gets a fixed sentence: a 502, the knowledge base search failed. The voice tool reports a bad gateway. Nova says it could not verify. And the call does not drop.
That's why our error messages are fixed text: AWS's words stay behind the wall. But it also means the server log itself must be masked before anyone shares it.

## 22:55 — The callback gate
The same tool mechanism carries one more job: the callback request. And here the stakes flip. A wrong figure can be corrected on a callback. A wrong phone number means nobody ever calls.
So split the claim in two. Suggested to Nova: the next question, from a fixed order of six. Kind of help, county, relationship, start time, name, and phone. Nova may follow that order, or not. Enforced by code: what counts as a fact, nothing saved until every field and the readback pass, and one file, never overwritten.
Three details count only if they are in the caller's own words: relationship, start time, and name. Watch the model pass relationship, daughter, when the caller has only said: my mom.
Pause and think. Why is it dropped?
The caller never said it. My mom tells us whose care it is, not who is calling. The model's arguments are not evidence. Only when the transcript holds the line, I'm her daughter, does the gate accept it.
The other fields, county, kind of help, age, hours, payer, language and notes, are taken from the model as given.
Now the save. Called too early, it is refused: missing field, relationship. With every answer in, it is refused again: confirmation required.
The phone gate is fail closed. The assistant's last turn must contain all ten digits in a row, and ask whether they're correct. The caller's very next turn must be a plain yes. A readback of the last four digits isn't enough. And an unrelated yes to an earlier question doesn't count.
Two oh one, five five five, oh one four seven. Is that callback number correct? Yes, that's correct. Now the gate opens.
A JSON file drops into the data intakes folder. It is opened in mode x, which means: create, and fail if the file already exists. If the model calls save twice, the second call gets already saved, and there is no second file.
And it is just a local file. Nothing goes to staff, a database or AWS, and the tool tells the model to say so: no coordinator has been notified, and no callback time is guaranteed.
One honest caveat. The readback check reads the transcript of what Nova planned to say. After an interruption, it could credit a readback the caller never fully heard. That's inferred, and a live test would settle it.

## 25:31 — Two paths, one retrieve
Retrieve has a second customer. Marco's typed question box, added on November 23, sends the same question with a POST to slash api slash ask.
The bridge checks the origin first, then a small form, and forwards with the very same HTTP client as the voice tool. But the body is plain: the question, and top K five. No program, no caller facts.
And it builds a different product. There is no model, so there is no answer. The page shows passages to read yourself, under a banner: these are passages from the knowledge base, not an answer. There is no re-sort, the passage shape is smaller, and errors become the page's own sentences: retrieve's 401 becomes the bridge's 502, and a timeout its 504.
Quick check: same question, two card stacks. Why are they different? Different query, with facts glued on or not. Different curated groups, because only one of them says county. And only the spoken path re-sorts by date.
What stays the same: two Bedrock calls, because the question itself names MLTSS. Same library, two front desks.

## 26:43 — One question, 19 stages
Now the whole journey of one spoken question, in nineteen stages, across four places: the browser, web, retrieve, and AWS.
One: you press Start, and the page checks the server and gets the microphone. Two: the WebSocket opens, and its origin is checked. Three: the session opens Nova's stream, with four tools and the system prompt. Four: ready. Five: you speak, about thirty one frames a second. Six: each frame goes to Nova as base 64.
Seven: Nova hears you stop, and your transcript reaches the page. Eight: Nova sends a tool use. Nine: a record, a task, a helper thread, and the spinner. Ten: the question is built and posted to retrieve. Eleven: the key, and the form. Twelve: find the knowledge base, once, and build the filter.
Thirteen: two Bedrock searches in parallel. Fourteen: our rules, the pin, and the cut to five. Fifteen: voice shaping, and the guidance note. Sixteen: the output is recorded, and the next poll shows the cards. Seventeen: three events back to Nova. Eighteen: Nova speaks. Nineteen: stop, wait up to four seconds for tools, and close the stream.
Three conversations: a held WebSocket, the thick Nova line, and one short HTTP letter. And the money lives only where an arrow crosses into AWS.
Pause and think. Which of the nineteen stages cost money?
Only the arrows into AWS. One stopwatch for the Nova line, running for the whole call, silence included. And coin slots on the two searches of stage thirteen: embedding the question, plus a vector query. Finding the knowledge base on the first lookup is a negligible one off. Everything on the laptop is free.
Some rough numbers, from the team's notes, written for the previous Nova. An open line costs about half a cent a minute, and a minute of Nova speaking about two cents. So a two minute call costs one or two cents. Each lookup's two searches, a fraction of a cent. Episode 10 checks the real bill.
So, who decides what you hear? Nova decides whether to look anything up, with which arguments, and the wording. Bedrock decides which chunks are near. Our code decides everything else: the stages that decide what is true, eleven, fourteen and fifteen, and the callback gate. And because a lookup is not guaranteed, the smoke test checks that one happened.
Milestone 2 built this path. Milestone 3 put a key and a reranker on it. Milestone 4 made the whole strip runnable without AWS: the AWS stages are played by fakes, so a robot can test it. That's episode 11.
Test yourself. Nova calls the lookup tool: who opens the HTTP connection, from which container, to which address? The answers, and eight more questions, are in the exercises. Next time, episode 5: the AWS account behind all of this.
