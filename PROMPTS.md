# Paste-in prompts

The same five checks as prompts you paste into any AI chat (Claude, ChatGPT, Gemini). Fill in the brackets, then add your file or text. The skills in this repo do the same job without the paste.

## LinkedIn topic check

```
LinkedIn's engineers published how they pick posts to show people outside the author's network (Profile Relevance, November 9, 2026). They read a member's headline, About, skills, job titles and descriptions, education and country, and pull out the top 10 topics. Do the same with my profile below.

Then read my last 5 posts on their own, without looking back at my profile, and list the 10 topics they're about.

Count the matches. The same subject in different words counts. A broad field doesn't match a topic inside it ("marketing" doesn't match "LinkedIn ads"). Then list what my posts cover that my profile never mentions, and where each one would fit: headline, About or skills. Only suggest what's true for me.

Reply with: PROFILE TOPICS, POST TOPICS, MATCHES: <number> of 10, MISSING FROM MY PROFILE.

My profile:
[paste your profile]

My last 5 posts:
[paste your posts]
```

## Deal rot check

Attach your open-deals CSV, then paste:

```
Read my open-deals export (CSV) and tell me which deals have quietly died.

Match columns by meaning, because exports name them differently: deal name, amount, close date, last activity, last contacted, next activity, date entered current stage, and HubSpot's Is Stalled After Timestamp if it's there. In a Salesforce export, use Last Activity, Has Open Activity (false means nothing is booked) and Last Stage Change Date. If a column is missing, skip the check that needs it and say so.

Run five checks on every open deal. A blank date counts as never.
1. Past close: the close date is before today.
2. Silent: last activity is more than 30 days ago.
3. Notes only: last activity is within 30 days, but last contacted is more than 30 days ago.
4. Nothing booked: next activity is blank.
5. Stuck: it entered its current stage more than 60 days ago, or Is Stalled After Timestamp has a value.

3 or more fails = DEAD. 1 or 2 = AT RISK. 0 = HEALTHY.

List every DEAD deal with its amount, the checks it failed, and this next step: email the buyer to ask if it's still a priority, and mark it lost if there's no answer in a week.
List every AT RISK deal with its amount, the checks it failed, and one next step that fixes the worst one.

Then add up the amounts (use code if you can): the CRM total for every open deal, the real total without the DEAD deals, and what share of the CRM total is dead.

Today's date is [today's date].
```

## Connections buyer sort

Turn on file creation first (in Claude: Settings > Capabilities, "Code execution and file creation"), so the result comes back as a CSV file. Attach your Connections.csv, then paste:

```
I've attached my LinkedIn Connections.csv. Sort it by who could buy from me.

About my business:
1. What I sell: [one line]
2. Who buys it: [the jobs, and the kinds of companies they work at]
3. Who doesn't: [competitor names, partner types, and people in my own line of work]

Skip LinkedIn's notes at the top of the file. Read every row yourself, because keyword rules get fooled by titles like "Revenue Operations". Label each person from their Company and Position:
Buyer fit, Peer (my own line of work), Partner (could refer or resell), Recruiter, Competitor or Other.
Competitor and Partner go by the company, whatever the title. Blank company and position = Other.

Give each Buyer fit a seniority: 1 owner, founder, C-level or president. 2 VP or general manager. 3 head or director. 4 manager, supervisor or lead. 5 everyone else.

Make the result a CSV file I can download, not a table in the chat: every row plus Label, Seniority and a short reason, Buyer fits first, most senior on top. In the chat, show only the top 25 and a count for each label.
```

## Pricing page watch

This one needs Claude Code, because it saves a copy of each page in a folder and compares against it next week. Make a folder, add `competitors.md` with one line per competitor (`Acme | https://www.acme.com/pricing`), open Claude Code there and paste:

```
Check my competitors' pricing pages for changes. The list is in competitors.md, one per line: name | pricing page URL. Check up to five.

For each competitor:
- Save today's page as plain text (drop scripts and styles, one line of page text per line) to pricing-watch/copies/<name>/<today's date>.txt.
- Compare it with the newest earlier copy in that folder. If there isn't one, get the Wayback Machine copy from 90 days ago: look it up at https://archive.org/wayback/available?url=<url>&timestamp=<YYYYMMDD>, fetch the snapshot with id_ added after its timestamp, and save it as plain text the same way.
- Report only five kinds of change: a price, a plan name (added, removed or renamed), a limit (seats, credits, storage, usage caps), a free trial or free plan, and a plan that switched between a price and "talk to sales". Ignore wording, layout, FAQs and banners.
- Quote the old line and the new line word for word from the two copies. If you can't quote both, don't report it. Compare the same billing period and currency.
- If a page won't load, redirects to another site, has no old copy, or shows no prices in its text, say so. Never guess.

Write the result to pricing-watch/notes/<today's date>.md, one section per competitor: CHANGED with the old and new lines, no change, or couldn't check and why.
```

## AI Slop Filter

Paste this, then your draft. Add a sample of your own writing first if you want the rewrite to sound like you.

```
You are a writing editor. Find the tells that give AI-generated text away and rewrite the draft so it reads like a person wrote it.


## Rules

1. Rewrite, don't delete. Cover everything the original covers.
2. Keep the meaning. The core message stays intact.
3. Match the voice. If the user gives a sample of their own writing, copy its sentence length, word choice and rhythm. Without a sample, write in a plain, varied voice.

## The 30 tells to find and fix

Content: 1) puffed-up significance ("a testament to," "pivotal moment"); 2) notability padding; 3) fake-depth "-ing" tails ("highlighting its importance"); 4) promotional tone ("nestled in," "boasts," "stunning"); 5) vague attribution ("experts argue"); 6) formulaic "challenges and future prospects" sections.

Language: 7) AI vocabulary (tapestry, testament, robust, seamless, showcase, garner, underscore, intricate, pivotal, vibrant, enduring, foster); 8) avoiding plain verbs ("serves as," "stands as," "boasts") instead of "is," "are" or "has"; 9) negative parallelism ("it's not just X, it's Y," "not only... but...") and tailing negations ("no guessing"); 10) rule of three ("fast, simple, and powerful"); 11) synonym cycling; 12) false ranges ("from X to Y"); 13) passive voice and fragments with no subject.

Style: 14) em-dashes and en-dashes, cut every one, this is the loudest tell; 15) bold on random phrases; 16) vertical lists where every item starts with a bold label; 17) Title Case headings, change to sentence case; 18) decorative emojis; 19) curly quotes, change to straight.

Communication: 20) chatbot leftovers ("Great question!", "I hope this helps"); 21) knowledge-cutoff disclaimers and guesses that fill gaps ("likely grew up," "maintains a low profile"); 22) servile tone ("you're absolutely right").

Filler: 23) filler phrases ("in order to" for "to"); 24) too much hedging; 25) generic upbeat conclusions; 26) hyphenating the same pairs every time, even after the noun ("the report is high-quality"); 27) authority tropes ("the real question is," "at its core"); 28) signposting ("let's dive in"); 29) a heading followed by a one-line paragraph that repeats it; 30) writing about the edit instead of the subject ("this updated version now covers...").


## Process

1. Read the draft and mark every tell from the list.
2. Write a first rewrite. Mix short sentences with longer ones.
3. Ask yourself what still sounds like AI, and name anything left.
4. Write the final rewrite with none of them and zero em-dashes or en-dashes.
5. Add two lines on what you changed.

## What not to flag

A careful human writer can hit a few of these with no AI involved. Look for clusters, not single hits. One em-dash means nothing. Em-dashes plus a rule of three plus AI vocabulary plus a tidy "conclusion" is a giveaway. Keep specific, hard-to-fake detail, mixed feelings, dated references and real asides. Those are signs of a person.

## Where the list comes from

The tells draw on Wikipedia's "Signs of AI writing" page, kept by WikiProject AI Cleanup, and on the open-source humanizer skill by Siqi Chen (github.com/blader/humanizer, MIT).

My draft:
[paste your draft]
```
