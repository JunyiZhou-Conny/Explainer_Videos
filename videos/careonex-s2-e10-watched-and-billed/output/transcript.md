# CareOneX S2 E10 · Watched and billed: every check is green, so how do we know callers got a good answer, and who sees the bill? One lookup into CloudWatch, one dollar to the bill

## 00:00 — 200 OK, worse answer
It's the twelfth of November, Milestone 3, and our retrieve service is running on AWS. The same question goes in twice: what is the income limit for MLTSS in New Jersey? Both times the answer comes back two hundred, OK, with three passages. Both times the health light on the box is green.
But look at the small tag under each answer. On the left, rerank status says used: the fine-tuned model put the passages in order. On the right it says fallback: the model was late, so retrieve gave up on it and kept Bedrock's order. The curated MLTSS card stays on top in both, because it is pinned after the rerank. What moved is the two cards under it. And the caller on the right waited up to a second longer. For a question that names no program, nothing is pinned, and the whole list would be in Bedrock's order.
Now ask the usual judges. The load balancer saw a two hundred: fine. E C S asked slash health and got ok: fine. The error counter reads zero: fine. And here is why slash health can't help: in our code, ok stays true even when the model never loaded, because lookups still answer, in Bedrock's order. It's an alive check, not a ready check.
The reranker was built to fail politely. That's a good design for callers, who never see an error, and a terrible one for anyone who only asks: is it up? So what noticed? A number our own code writes down: fell back, one. Caroline built the code that writes it, just after midnight on November twelfth.
Her monitoring asks three questions, not one. Was each lookup answered? Was it answered well? Was the model trained well? In this episode we follow one lookup into CloudWatch, Amazon's monitoring service, to see who answers each question. Then we follow one dollar, to see who pays for all of it, and who can even see the bill.

## 01:57 — Diary, thermometer, smoke detector
First, five words that sound alike but aren't. A log is a diary. Every line is a sentence with a time stamp, and you read it when something went wrong. Ours live in one log group, a folder of diaries that Express Mode created for the retrieve service, and each line is kept thirty days.
A metric is a thermometer. It is one named number, recorded again and again, so it can be drawn as a line. Ours live in a namespace called CareOneX Retrieve, for example rerank latency, and they're kept for fifteen months, rolled up into coarser points as they age.
An alarm is a smoke detector. It's a rule on a metric, with three states: OK, alarm, and insufficient data. You don't watch it. It shouts.
The notification is the shout reaching a person. Our alarms post to a mailing list for machines, an S N S topic called A C two fifteen alerts, which e-mails the team. And a dashboard is the wall of gauges you glance at: one saved page of graphs. Data flows in that order. Our log lines become metrics, metrics trip alarms, alarms send notifications, and the dashboard draws the metrics.
Now attach the three questions. Answered? AWS measures that for free: the load balancer counts its own errors and response times. Trained well? That's the twin trick from episode seven: the trainer prints a line, and SageMaker draws it. But answered well? Nobody at AWS knows what a fallback is. That number we had to make ourselves.
Quick check. The alarm went off. Which of the five do you open to learn why?
The diary, the log. The metric only says how much; the log says why.

## 03:45 — One lookup, two lines
Let's follow one lookup. The timings come from a real lookup on the afternoon of November twelfth; the question is our usual one. The search took four hundred forty-two milliseconds, and the rerank another four hundred nineteen. So the caller waited at least eight hundred sixty-one milliseconds, plus a curated search that runs alongside and sits inside neither number. Only the load balancer sees the whole wait.
When the lookup is done, the function's last two lines each print something. The first writes a line for people. The second writes a line for machines.
The human line says how long the search took, how many hits came back, whether the rerank was used, and, at the very end, the first eighty characters of the question, kept on purpose for debugging. Its four forty-two is the search alone, not the whole wait. The two lines leave through different doors. Python's logging writes to standard error. A plain print writes to standard output. And the web server adds a third, thin line on standard output: an access line saying the request got a two hundred.
But our code makes no network call. So who carries a print out of the container to AWS? E C S does. Its log driver collects both doors and ships every line, wearing the execution role you met in episode nine. They all land in the same log group, kept thirty days. And the diary is mostly noise: on the twelfth there were almost fifteen thousand lines, for eight real lookups.

## 05:16 — The funnel: EMF
Here is the trick. CloudWatch Logs looks at every line in the group. If a line is pure JSON, and carries a block called underscore A W S, it is a receipt in the Embedded Metric Format, E M F for short. The human line starts with the word info, so it bounces off. The access line bounces too. The machine line goes in. Its A W S block is a stencil: it names four fields as metrics, and CloudWatch punches them out. Search latency. Rerank latency. Rerank fallback, zero here. And lookups, one.
Remember the red one from the start? This is its real form, one field in a line like this. Three more fields ride along without being metrics: the rerank status, the error reason, and the passage count. They stay in the diary, searchable, at no metric cost.
Why a plain print, and not the logger? Because the logger puts a word like info in front, and then the line isn't JSON any more. And it only prints when a switch called CareOneX E M F is set to exactly one. Spaces are ignored, but the word true does nothing, and a test checks that.
Each metric is also cut by one label, the rerank mode. A label like that is called a dimension: one line on the graph per value, and we only have a handful of values. That's why every alarm names the value it watches.
One thing is deliberately not a label: the question. A question can carry a caller's age, county and income. And as a dimension, every different question would become its own metric, each one billed. To be plain about it, the question reaches CloudWatch only in the human line, its first eighty characters, kept thirty days. The machine line never has it, and a test checks that too.
Program would be a judgement call: a handful of fixed values, so a few extra metrics at about thirty cents a month each. Question, never: personal data, and no limit on the bill. Now notice what never prints a machine line at all. A lookup that failed with a five oh two. A call to slash rerank. A lookup in mock mode. And anything on your laptop, because the switch is set in exactly one file, the cloud service definition. Our code never calls an AWS API and holds no permission of its own. It just prints, like the trainer in episode seven: same trick, other format.

## 07:56 — The dashboard
All of this lands on one page, the dashboard. It's built on a grid of three rows, and each row answers one question. The note at the top says it plainly: a fallback is not an error, so it shows here, and not in the error count.
The top row is ours, made from those printed lines: lookups, rerank time with two lines drawn across it at eight hundred and a thousand milliseconds, fallbacks, and Bedrock search time. This row answers: answered well?
The middle row is what AWS measures for free at the load balancer and the container: server errors, response time, C P U and memory. Target just means our container, as the load balancer sees it. This row answers: answered?
The bottom row is the training job from episode seven: trained well? The file in git holds placeholders instead of real load balancer names, and a setup command fills them in, so no ids live in the repository.
And on November twelfth it showed what a quiet test service looks like: two or three lookups at a time, rerank time well under the lines, zero fallbacks, zero errors, and a nearly idle C P U.

## 09:08 — The average that lies
Why does that panel draw p ninety-five, and not the average? Take a hundred lookups. Ninety-five take three hundred milliseconds, and five take three seconds. The average is four hundred thirty-five. Sounds fine. But one caller in twenty waited three seconds.
Think of p ninety-five as a yes or no question: are more than one in twenty callers slow? Start with ten slow lookups out of a hundred. The average is five hundred seventy, and p ninety-five sits at three thousand.
Now move slow dots back, one at a time. The average slides a little each time: five forty-three, five sixteen, four eighty-nine, four sixty-two. P ninety-five doesn't budge. Then one more step, to four slow in a hundred, and it flips straight down to three hundred. The average slides; p ninety-five flips exactly when the slow share crosses one in twenty. That's the line you want an alarm to watch.
One honest caveat, for a quiet service. Quick check. Three lookups in a five-minute bucket took five seventy-one, five ninety and six twelve milliseconds. What is p ninety-five?
Six twelve. With three lookups, p ninety-five is simply the slowest of the three, and p fifty is the middle one.

## 10:27 — Three tripwires
Caroline set three tripwires. The first: any server error from our container in five minutes. The second: three or more fallbacks in five minutes. The third is the early warning: rerank p ninety-five above eight hundred milliseconds, for three five-minute buckets in a row. Fifteen minutes of smoke, not one burnt toast.
All three treat missing data as not breaching. A quiet night with no lookups is not a fire: no data, no alarm.
Why eight hundred? Watch the reranker's stopwatch. On a MacBook its median was one hundred sixty-five milliseconds. On Fargate with four v C P U, five hundred fifty-nine. At one thousand is the cliff: the deadline, where retrieve abandons the model. Eight hundred means you're walking toward the edge. At two v C P U the median was nine hundred seventy-six, right on the edge, and four lookups in twenty fell off. That's why the service went to four.
When the hand passes a thousand, the model is dropped mid-thought, the passages leave in Bedrock's order, and one fallback token drops into the bucket. If the model is missing entirely, the hand never even starts, and the token drops anyway.
Quick check. The model folder is missing from the image. Which alarm fires?
The fallback alarm, but only if three callers hit it within five minutes. Rerank time is near zero, so p ninety-five stays quiet. And on our real traffic, two or three lookups per bucket, maybe never.

## 12:09 — The e-mail, and the fourth alarm
Did the chain really reach a person? Caroline tested it without breaking anything. At three in the morning, UTC, she forced the error alarm into the alarm state by hand. One e-mail went out, and one arrived. About a minute later, CloudWatch checked the real numbers and set the alarm back to OK by itself. One detail mattered: the subscriber had first confirmed the e-mail that AWS sends. Unconfirmed, nothing is delivered.
There's a fourth alarm the team didn't write. Express Mode built its own, which watches each new deploy and pulls it back if errors spike. It rolled back one deploy at twenty-five past midnight that night, and a retry eight minutes later went through. The runbook warns that malformed test calls can trip it and undo a good deploy. Either way, it e-mails no one. Ours are the ones that tell people.
Now a harder case.
Probably none of them. The error alarm counts errors our container returned, and the container is silent. The fallback and latency alarms get no data, and no data reads as fine. The load balancer's own errors are a separate metric that nobody watched. Something does notice, though: E C S sees the dead task and starts a new one. In between, a few minutes of five oh threes go unnoticed by every alarm of ours.

## 13:43 — In the light and in the dark
Let's put it all on one map. In the light: the load balancer, the container's C P U and memory, our own lookup numbers, and the training job. Bedrock's search is in half-light: we only see how long it took.
In the dark: the whole voice side. The voice agent and the web bridge run on your laptop and log to your terminal, and the voice side carefully leaves the question out. How good the speech was, and whether the answer was right, are checked offline, in evaluation, not here.
Also dark: four hundred errors, like a bad key. The load balancer's own five oh threes. Very low traffic, where an alarm that needs three fallbacks can never count to three. And money.
And since November twenty-sixth, everything. The service was deleted after grading, because it bills by the hour, so the dashboard has nothing new to draw. The dashboard and the alarms may still exist, watching nothing; the repository doesn't record deleting them.
In Milestone 4, nothing ships to CloudWatch. The only watchers are the compose health checks, and they ask the same alive question as E C S. A fallback is green there too.
Every one of these watchers was built to notice a bad answer. None of them was built to notice money.

## 15:03 — Five prices
Part two follows that coin. Our team's own documents give five prices for the same service. About fifty dollars a month. A dollar seventy a day. Two fifty to three dollars a day. Three to four dollars a day. And five sixty to six ten a day, or a hundred seventy to a hundred eighty-five dollars per thirty days.
Same service. Which one is real? And why can only one person on the team check? Before we decide, we need to know how AWS charges at all, because it doesn't charge one way. It has three meters, plus rent.

## 15:46 — The coin slot
The first meter is a coin slot: you pay per use. A voice call to Nova Sonic is priced in tokens, and Nova cuts speech into about twenty-five tokens a second. Our page streams the microphone for the whole call, so silence costs too.
Listening is priced at three dollars per million tokens, so five minutes of open microphone is about two cents. Talking back costs twelve dollars per million; if the agent talks for two of those minutes, that's about four cents. So a five-minute test call costs six to eight cents, as the team's table says.
One footnote: the team's prices are for Nova two, and we run Nova two point five. Whether it costs the same isn't written down.
Bedrock's Knowledge Base charges per search, a fraction of a cent each. A lookup that names a program drops two coins, because it runs two searches.
One coin is dropped by us, not by callers. Every pipeline run ends by starting a Knowledge Base ingestion job, and that job is billed. That's why the team asks before anyone runs just run on the shared account. And when nobody calls, the coin slot stays silent.

## 16:58 — The stopwatch and the taxi
The second meter is a stopwatch. SageMaker rents you a GPU by the second, and stops when the job ends. Our graded training run took three hundred nineteen seconds: six and a half cents. A failed run on November fourth ran longer, and cost about fifty cents.
The third meter you met in episode eight: the taxi meter. It charges by the hour while the thing exists, used or not. With nobody calling, our service cost about six dollars a day. The Cloud Run service from the course could scale to zero. This one can't.
Quick check. The training job has ended, the service is still up, and nobody calls for a week. Which meters are still running?
Only the taxi, plus a little rent. That's about forty dollars for the week, roughly six hundred times the whole training run.

## 17:51 — Five prices, one service
Now the five prices. They aren't five opinions. They're three sizes and two shopping lists. The fifty dollars a month is the one v C P U plan: a dollar seventy a day, times thirty, is fifty-one. That's our best reading of where it came from; the documents don't say.
Two fifty to three a day is two v C P U, counting the task and the load balancer, but not the public addresses. Three to four is the same size with them; the runbook's own row says three thirty to three eighty.
And five sixty to six ten a day is what actually ran: four v C P U, chosen after that nine hundred seventy-six millisecond test. The receipt per hour: about twenty cents for the Fargate task, two cents for the load balancer, and a few cents for the public addresses. About a quarter of a dollar, every hour, callers or not.
The meter started just after eleven at night on November eleventh, at two v C P U, and was resized to four about twenty minutes later. It ran until the twenty-sixth. Fourteen or fifteen days at that rate is roughly eighty to ninety dollars. That's a guess from dates and list prices, not a bill.
Your own Milestone 4 task file already says so: the team plan's fifty dollars a month is lower than the runbook, so check which size you left running. Three documents still carry that fifty, which prices the service that ran at about a third of its real cost.
Why only a guess? Because of what the bill looks like. It's itemised by AWS service, not by project. Our one service shows up as three lines: the Fargate task, the load balancer, and the public addresses, mixed in with the production business's own. The training job carries a project tag, but the service carries none, so its lines can only be picked out by date. A fix for Milestone 5: tag the service.
And who could check the real number? Only the account owner can open the itemised bill. For any cost table, ask two questions: which size, and what's on the receipt?

## 19:59 — Smoke alarms, not sprinklers
So what watches money? AWS Budgets, the money version of an alarm. Two carry the course's name. One is thirty dollars a month for Bedrock, from Milestone 1. The other is forty dollars for SageMaker, from the start of Milestone 3; an earlier plan said twenty. Each e-mails the account owner at fifty, eighty and a hundred percent, and when the month's forecast crosses the line. There's also a two hundred dollar budget for all services. The team notes only say that it exists: not who set it, when it e-mails, or to whom.
Watch the Bedrock budget fill. At each mark, an envelope goes to the owner. At a hundred percent, nothing else happens. Calls keep working, and the bill keeps growing. A budget is a smoke alarm, not a sprinkler: nothing turns off.
Now notice the gap. The taxi meter isn't under either course budget, because neither covers Fargate or load balancers. Only the two hundred dollar catch-all does.
The runbook's plan was to deploy shortly before grading and delete it right after. Instead, the taxi ran for two more weeks. Would anything have told anyone? Not our four alarms: they watch answers, not money. Not the two course budgets: they don't cover the taxi. Only the catch-all could. And even if it used the same marks as ours, the taxi alone never reached half of two hundred.
Only the catch-all, and only if the whole account's spending, or its forecast, crossed its first mark. That total includes production, which we can't see from here. So probably nobody's alarm saw our taxi; that's a guess only the owner can check. And your own view? Your key opens two of the three budgets, the two named A C two fifteen, and none of the bill.

## 21:57 — What still bills tonight
After the taxi stopped, what's left is the fourth instrument: the piggy bank. That's rent, for things that are stored, whether anyone uses them or not.
The API key's secret costs forty cents a month, flat, whether anyone reads it or not. The three alarms cost about ten cents a month each, if they survived the teardown.
The training job's logs were given no expiry date, so they only grow, while the retrieve diary shreds its lines after thirty days. And the data bucket keeps every old version of every file it has ever held.
Everything else is cents or free: the container images, the vector index, the data snapshots, the dashboard, the roles, the budgets themselves. The vector index is cheap because of a season one choice: S3 Vectors, not a search cluster with a minimum of about a hundred seventy-five dollars a month. All together, the rent comes to roughly a dollar or two a month. That's a guess, and you can check it yourself.
And the meters that run by the hour? The service is deleted. The training jobs have ended. No model endpoint was ever created. And custom metrics are billed only while something publishes them, which nothing does now.

## 23:12 — Your cost checklist
Here's what you can check tonight, in two minutes, without asking anyone and without spending anything. First, the two budgets you're allowed to read: the limit, what's been spent, and the forecast. Keep the account number in a variable, and never echo it. Second, is anything that bills by the hour still running? List the E C S services in the default cluster: expect none. List the training jobs in progress: expect zero.
Three things need the owner, Nadir. The real bill, broken down by service, which would settle the eighty to ninety dollars. The two hundred dollar budget. And the account-wide billing metric, which includes the production business, so ask before you look.
And a short list your role can run, but you never should. Set alarm state looks harmless, but it e-mails the whole team. Delete alarms removes the watchers. Get secret value prints a secret. The team's rule is simple: read-only describe, list and get calls are fine, unless they print secrets; ask before anything that costs money or changes AWS.
Allowed is not harmless. It changes an alarm's state, and the alarm e-mails everyone on the alerts list, exactly what Caroline's test at three in the morning did on purpose. One last thing about Milestone 4: it added no AWS at all. Its one AWS action was switching the taxi off, and that task was addressed to you.

## 24:49 — Recap: watched and billed
Let's put it together. One lookup prints two lines. One is for people. The other becomes four numbers, a graph, a tripwire and an e-mail. And none of it notices money.
One dollar can be spent three ways: per call, per second while a job runs, and per hour while something simply exists. Plus rent, for whatever is stored. The clever part, the GPU training, cost six and a half cents. The cheapest-looking thing, a small computer waiting for callers, was the expensive one.
Pause here and test yourself; the answers are in this episode's notes. Next time: continuous integration, a watcher that looks at the code before it ever ships.
