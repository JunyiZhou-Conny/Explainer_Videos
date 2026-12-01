# CareOneX S2 E5 · One badge: why can you see production's names but not read one line of them?

## 00:00 — Signed in, and not
Three lines, one laptop, one afternoon. In the first, you ask Amazon who you are, and it answers. You are signed in.
In the second, you list the log groups and load balancers in our account. Between our own names sit names you never made, starting with CareOneX. You try to read one line from one of them. Access denied.
In the third, you start the voice client from the command line, and it tells you to set your AWS credentials first. As if you were not signed in at all.
Signed in. Able to see their names, unable to read them. And your own app says you are not signed in. Whose building is this? By the end of this episode you will be able to explain all three lines. You will also know every AWS service our project touches, which ones cost money right now, and which ones we never used.

## 00:52 — Two businesses, one building
Start with three words. An AWS account is a walled building with one bill: everything inside is paid for together. A region is the city where the rooms are, and ours are in Northern Virginia, U S East one. And IAM, identity and access management, is the security desk's rulebook: who may do which action to which thing.
Now the surprise. This building is not ours. It is Nadir's production account, and behind a glass wall run the rooms of the real CareOneX business. We are visitors. In September, Nadir switched on the reception desk and made one kind of visitor badge, called AC215, for the four teammates. He keeps a second, stronger key for himself.
What keeps visitors out of production is a naming rule. Everything the course creates is called ac215 dash something. Everything production owns is called CareOneX dash something. Our rulebook only ever names the first.
Why not a separate account? The team's notes call this acceptable for a course team working on synthetic data, and say to move if the team grows or real calls arrive.
Quick check: a new bucket is called CareOneX dash test. Can your badge touch it? No. The rulebook never names it, and silence means no.

## 02:13 — From face to badge
How does a person become a badge? Follow the ten stations on the strip at the top. Station one is an invitation e-mail: open it the same day, because the link expires. Station two is a command you run once, AWS configure SSO. It asks for a session name, the portal address and the region, then offers the only account and the only role you have, AC215, and saves a profile called careonex-team. Look at what it writes into your dot AWS folder: names and an address. No keys.
Station three is AWS SSO login. A browser opens, and you prove who you are with your password and a second factor on your phone. That is the only step where a person is checked.
Station four: the reception desk, called IAM Identity Center, remembers that sign-in as a token in a cache file on your disk, with a clock of its own.
Station five: whenever a tool needs to act, it carries that token to STS, the badge printer. STS prints temporary keys, an access key, a secret and a session token, stamped AC215 and good for eight hours.
Station six: get caller identity holds the badge up to a mirror. The answer is an address with three parts: the building, which is our account number, hidden here; a role whose name starts with AWS Reserved SSO, then AC215; and your session.
Three words that sound alike are worth separating. The permission set, AC215, is the template Nadir edits in one place. The role is what that template becomes inside the account. The profile, careonex-team, is your laptop's nickname for this account plus this role.
Notice what is missing. Nobody on the team has an IAM user, a permanent badge with a key that lives on disk forever, like the one in the course's lecture fifteen. That is a choice: temporary keys, a second factor, and one place to revoke.

## 04:17 — The 8-hour clock, and the gate on just up
Now watch one day. You sign in at nine, and the badge signs every call you make: nine, eleven, two o'clock. At half past five, the next call bounces back: expired token.
There are really two clocks. The role keys on the badge last eight hours, but the command line quietly prints fresh ones while your sign-in is still alive. The second clock is the sign-in itself, the token in the cache, and when that one runs out, nothing can print new keys. That is our reading of how AWS sign-in works; how long the second clock runs is a setting only Nadir can see.
The fix is the one you already know. AWS SSO login runs stations three to five again, and a new badge comes out. And the clock is a feature, not a nuisance: a lost laptop, or a teammate who leaves, stops working by itself within eight hours.
Station seven is a gate. Before just up starts anything, it asks STS whose badge this is. If there is no answer, it prints sign in first, with the exact login command, and stops before Docker builds a single container. Why check so early? Because a container that starts without a badge fails much later, deep inside a voice call, with a far less helpful message. That gate is one line in the justfile, and you wrote it on November twenty-third.

## 05:45 — The badge enters a container
Station eight. Our code does not run on your laptop directly; it runs in containers. A container is a sealed box with its own folders, started from an image, and Compose is the file that says which boxes just up starts and what each one sees. Episode six builds them. One warning about words: an AWS profile picks which badge, while a Compose profile picks which group of boxes.
Your badge lives in your dot AWS folder on the laptop, and the box cannot see your laptop. So Compose opens a tunnel: that folder appears inside the box, and three sticky notes tell the AWS library which profile and which region to use. The file's own comment says it plainly: nothing is baked into images. If an image were pushed anywhere, no key would travel with it.
Inside retrieve, the AWS library for Python climbs a fixed ladder: keys in the environment first, then your profile, then other places, and on AWS, a role attached to the machine. It finds your SSO profile and reads the token through the tunnel.
Now a question for you. Why is that tunnel two-way? Why may the box write into your folder, not only read it?
Because the library does not only read your cached sign-in, it rewrites it when it refreshes. With a read-only tunnel, retrieve could not refresh its keys.
Our second box, web, behaves differently. Inside it, the voice library copies the badge's three slots into environment variables the first time it runs. On every later call it finds them already set, and never looks through the tunnel again. That is our reading of the code; nobody has tested it past an expiry yet.
So, at five thirty-one you log in again. Does the browser call work without restarting anything?
The search part does: retrieve prints fresh keys from the refreshed cache. The voice part probably not, because web is still holding the morning's keys. Log in again, and if a call still fails, run just down, then just up.

## 08:09 — Three switches and a signed envelope
Three switches change that tunnel. The first is mock mode. Just demo starts the same two boxes with an empty list of folders, so the tunnel is bricked up and a fake Bedrock answers inside. No badge, and no bill. You wrote that empty list too, on November twenty-third. And that is where Milestone four is graded: on a grader's laptop and on the CI runner, and neither has an AWS account.
The second is Windows. The tunnel starts from your home folder, and if the home variable is blank, it points at an empty folder at the root of the disk. The one-line fix from season one is still true: set home to your home folder in PowerShell.
The third is the cloud. On ECS there is no laptop and no profile at all. The container gets a badge of its own, a hat, and hats are part two.
Now follow the season's question through retrieve, signed by your badge. To find its library, retrieve first asks STS which account it is in, and builds the bucket name from that number. It reads a small config file from that bucket to learn the knowledge base's I D, and only then calls Bedrock's retrieve. Ask a second question, and only Bedrock lights up: the account and the I D are remembered for the life of the process.
Open one of those envelopes. It is an ordinary HTTPS post to a regional address. The secret key never travels: it stays in the box and computes a signature, which goes into a header with the key's I D, a timestamp and the session token. AWS recomputes the signature, checks the clock, and only then opens the rulebook.

## 09:53 — The voice quirk
Back to the hook's third line. In front of the Nova stream stand two gates. Gate B is our resolver: it tries keys in the environment, then a credentials file, then your SSO profile. Your badge would pass its third lane.
But gate A, the preflight, stands in front of it, and it only looks for keys in the environment or a file called credentials in your dot AWS folder. SSO never creates that file, so gate A turns you away with that five-line message.
The team's fix is to touch that file, which creates it empty. Gate A sees that the file exists and opens. Gate B finds nothing inside, skips it, and still uses your SSO lane.
The browser page never meets gate A. The web bridge skips the preflight on purpose, because it rejects valid SSO profiles, so only the command-line client and just smoke trip on it. The check dates from the very first commit, and in October you moved it into the provider registry. It is a usability bug, with a one-line fix waiting.
Quick check: does the browser page need the empty file? No. The web bridge never calls the preflight.

## 11:06 — The rulebook
Every call your badge signs is checked against one rulebook, the policy inside the AC215 permission set. It is a list of thirty-one sentences, called statements. Here is one, course buckets: allow these eighteen S3 actions, from creating a bucket to deleting an object, on every bucket whose name starts with ac215 dash, and on everything inside it. Who? Whoever wears the badge. Doing what? The actions. To which things? The resources.
Each resource is written as an ARN, a postal address: service, region, account, thing. Quick check: our bucket address has no region and no account in it. So how does AWS know whose bucket it is? S3 bucket names are global across all of AWS, so the name alone must be unique. That is why ours ends in the account number, and why we never show it.
Now a Deny, the SageMaker instance guard. It denies the seven actions that create SageMaker jobs, on anything, if any requested machine type is not on a list of seven. It is not about production at all. It is a money guard: no renting a giant GPU machine, even under our own names.
AWS reads the rulebook the same way for every request. First, does any Deny match? Then the answer is no, whatever else says yes. Next, does any Allow match? Then yes. Otherwise, no. Run one writes a chunk into our bucket: no Deny, and course buckets allows it, so yes. Run two starts a training job on a huge GPU machine: an Allow matches, but the guard's Deny catches it first, so it is an explicit deny.
Quick check: reading an object from a production bucket. Deny, Allow, or neither? Neither. No statement mentions it, so the answer is an implicit deny. That silence is what protects production.
One number to remember. The rulebook may hold ten thousand two hundred and forty characters, and ours uses about nine thousand, close to ninety percent. There is room for about one more widening, so if Milestone five needs a new door, ask Nadir early.

## 13:24 — The staircase, the declined shortcut, and the proof
The rulebook did not arrive at once. It grew like a staircase, one step for each thing the team needed. September twenty-ninth, Milestone one: the badge and one door, the voice. October third, Milestone two: the library, with S3, the vector store, the knowledge base and Titan. October twentieth: more models, to compare. November fourth, Milestone three: training on SageMaker, and a shelf for images. November eleventh: a deployment, with its logs, alarms, dashboards and a secret, plus the two money guards.
At that last step the team first asked for the easy version: four of AWS's ready-made full access policies. Nadir said no. Think about why.
Full access means everything for that service, everywhere in the account, and the account includes production. A teammate could have deleted production's stacks, run their own container as the production API, read every production log, changed its network, or replaced its images. The naming rule is the fence, and full access erases it.
Then the proof that the narrow version works. Nadir asked the policy simulator fifty-one test questions: twenty-four should be allowed and twenty-seven refused, and every answer came back as expected. Of the twenty-seven refusals, twenty-five are silence, and only two are the money guards. Live checks on five production resources were refused too. The shortest proof is two lines: create an empty SageMaker experiment called ac215 smoke, and it works; call it CareOneX smoke, and access is denied.
Along the way, three of those steps added something else: hats. One on October third, one on November fourth, and four on November eleventh. By November eleventh there are six hats. Who wears a hat, if not you?

## 15:31 — Hats for machines
Part two: the doors. Start with a confession about your badge. It is a hat too: a role, worn for a while, and its tag says who may wear it, people who passed SSO and a second factor.
A role is a hat with permissions. Nobody owns it; whoever is allowed puts it on, and STS prints the same three-slot card for a machine as it does for you. Every hat carries two tags. Inside the brim, who may wear it: the trust policy. On the crown, what it lets the wearer do: the permission policy. Take the knowledge base hat. Its brim says only Bedrock, and only for our account. Its crown says read the knowledge bucket, use the vector store, and call Titan.
A person proves who they are with a password and a phone. A training job has no face, so its hat names the AWS service that may wear it. The knowledge base hat went to Bedrock's ingestion in October. The SageMaker hat went to the training bench on November fourth. The scheduler hat may only start ac215 pipelines, but nobody ever set that clock.
The last three belong to one container in the cloud, and episode nine opens them. AWS also makes hats for itself, called service-linked roles. But all six of ours were made by Nadir, each for exactly one kind of machine.
Quick check: who may wear the knowledge base hat, and who may not? Only Bedrock, and only for our account. Not you, and not a container.

## 17:03 — Handing a hat: PassRole and the confused deputy
You cannot wear a machine's hat, and you cannot edit one. But you can hand one to a machine, and that is called pass role. It is powerful: hand a strong hat to a machine you control, and you have borrowed its powers. So our rule names both sides: which hats, only those named ac215 dash something, and to which services, a list of five.
Hand the ECS task hat to ECS: allowed, and the team proved it live by registering a test task. Hand the same hat to Lambda: refused, because Lambda is not on the list. Hand a production task hat to ECS: refused, because its name is not ours.
The trust side has its own lock. AWS services are shared by every customer, so a trust policy that only said ECS could let another customer's ECS borrow our hat. That trick has a name: the confused deputy. So our hats also name our account, either directly, as the source account, or inside the address of the job allowed to wear the hat. The SageMaker hat does it the second way.
Our hats say ECS, and also only for our account. Why is ECS alone not enough?
Because ECS serves every AWS customer. The account condition stops another customer's job from borrowing our hat.

## 18:34 — The atlas I: people and data
Now the map of every door: the service atlas. It has five columns, people, data, models, compute and operations, and a grey shelf below for things we never used. Money runs on four meters: a coin slot that charges per call, a stopwatch that charges while something runs, a taxi meter that charges every hour something exists, and shelf rent for storage.
First, one spoken question lights only the doors it uses on every call: Nova Sonic, Titan, the knowledge base, the vector store, STS, and S3.
The people doors are free: the reception desk, the rulebook, the badge printer, and the policy checker Nadir used for his fifty-one tests.
The data doors cost a little every month just by existing, because storage is rented by the gigabyte-month. The knowledge bucket holds the library's shelves, its snapshots and the reranker's data, with versioning, so old copies stay. A second bucket holds SageMaker's output. The vector store is the shelf the knowledge base searches, chosen because it costs cents a month instead of about a hundred and seventy-five dollars. The knowledge base itself charges when asked, not when idle. And ECR is a private shelf for our Docker images, about five cents a month for the retrieve image.
You know what the knowledge base does from season one. Here, it is just a door.

## 20:03 — The atlas II: models
Bedrock is a menu of hosted models you call by name. You pay per use, and nothing while idle. Two models carry the product. Nova two point five Sonic hears and speaks, and its older sibling, Nova two Sonic, is one setting away. Titan text embeddings turns text into vectors, for the chunks and for every question.
A second band was let in on October twentieth so the team could compare. Nova Pro writes answers and Nova two Lite judges them, in the offline evaluation. Cohere Rerank competes with our own reranker. And Nova Lite plans extra searches in one optional search mode of retrieve, which is off by default.
Some of these model names start with U S dot. That marks a cross-region profile: AWS may serve the call from any U S region, but the bill and the rulebook still go through our account.
The third band is allowed but never called: Nova Micro, two embedding models, Voxtral, Polly, and two Claude models that AWS had not even enabled for the account in October. They appear only in the permission documents, never in our code. An allowed door you never open costs nothing.
Quick check: which model bills even while nobody speaks? Nova Sonic. The microphone streams the whole session, so silence is billed as input too. Close the call when you are done.

## 21:28 — The atlas III: compute, operations, and the shelf we never used
Compute is where money moves fastest. A SageMaker training job rents a GPU by the second and hands it back, and the graded run cost about seven cents. The pipeline that strings the steps together is only a definition, and that is free.
The Milestone three deployment was different. It rented a computer, a receptionist called a load balancer and a public address, all by the hour, used or not: about six dollars a day. So it was switched off on November twenty-sixth, after grading. The private street, its door lists and the autoscaler pinned at one were free.
Operations is the building's diary, alarms and locks: logs, three alarms, a dashboard, an alert topic, the secret that holds our API key at about forty cents a month, and two budgets, thirty dollars for Bedrock and forty for SageMaker. A budget is a smoke alarm. It e-mails Nadir, and it stops nothing.
And the grey shelf: things you might have expected, which we never used. There is no Kubernetes anywhere; ECS played that part, in Milestone three only. No Lambda, no App Runner, no Step Functions. CloudFormation is how production is built, not us. There is no model registry and no SageMaker endpoint. And Cost Explorer, the itemised bill, opens for the owner only.
Look at the whole atlas once more. Nobody is using anything right now. Which meters are still running?
Only shelf rent, plus maybe three alarms: the images, the secret, the logs, two buckets and the vector store. No coin drops without a call, no stopwatch runs without a job, and the taxi meter stopped on November twenty-sixth. Our estimate is one or two dollars a month, and episode ten does the bill.

## 23:26 — What you can and can't see
Back to the hook's second line. IAM can only fence what it can name, and some list everything actions cannot be limited to a prefix. Listing log groups, load balancers, ECS services, image shelves and metrics works across the whole account. So through the glass you see production's names, but never their contents: its log lines, its secret, its bucket or its database.
Two lists were withheld on purpose: all secrets, and all alert topics. Their names alone would say too much about production.
Your view of money ends at two course budgets. Cost Explorer is closed to you, and the account's overall budget is probably closed too.
Now the strongest door your badge opens. Describe secret, on the secret that holds our API key, returns a name and a date, and nothing more. Get secret value would open the padlock, because the rulebook allows it on every ac215 secret. The team rule is never to let a value print, because it would land in your terminal, its history and any screen recording. The runbook captures it straight into a variable, so nothing is printed.
Quick check: your badge may read those secret values, so why don't we, plainly? Because the value would print. Capture it in a variable, or don't run it.
Last, why do we blur a harmless-looking bucket name? S3 names are global, so ours carries the account number, and that number is the one thing this public video never shows. A bucket name is an account number in disguise.

## 25:00 — Recap and test yourself
One building, one badge, one rulebook, six hats, and five shelves of doors.
The badge and its first door came in Milestone one, the library doors in Milestone two, and compute and operations in Milestone three. Milestone four added no AWS at all.
Now the three lines from the start. You were signed in, because SSO gave you an eight-hour badge. You could see production's names, because some lists cannot be fenced by name. You could not read them, because no rule says yes, and silence means no. And the voice client complained because its preflight is stricter than the lock it guards.
Our code runs in three places. On your laptop, with your badge through the tunnel. In the Milestone three cloud, under a hat, deleted on November twenty-sixth. And on a grader's laptop or a CI runner, with no badge at all, in mock mode. Milestone four is graded entirely in the third place.
Quick check: what did Milestone four add to AWS, a role, a bucket, a service, or nothing? Nothing. It deleted the one thing that billed by the hour.
Pause here and try the seven questions on the card. Next, episode six follows one line of code into a container, episode seven puts the SageMaker hat to work, episodes eight and nine open the ECS hats, and episode ten counts the coins.
