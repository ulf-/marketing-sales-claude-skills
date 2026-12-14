---
name: linkedin-topic-check
description: Check whether your LinkedIn profile and your last 5 posts point at the same topics, using the steps LinkedIn's engineers published for Profile Relevance (LinkedIn Engineering Blog, November 9, 2026). Use when someone says "check my LinkedIn profile against my posts", "LinkedIn topic check", "what does LinkedIn think I post about", or pastes a profile and posts.
---

# LinkedIn topic check

On November 9, 2026, LinkedIn's engineers published "Profile Relevance: Boosting Feed Relevance with LLMs at LinkedIn". It explains how LinkedIn picks posts from people you don't follow. A large AI model turns each member's profile into a member prompt (headline, summary, key skills, work history, education, plus country) and pulls the top 10 topics from it. Posts are read from their text, title and video transcript, plus the author's location. Then the two sides are matched.

This skill runs both sides on you:

- Prompt 1 reads your profile the way the reader side does. It shows the 10 topics LinkedIn's kind of model would say you care about.
- Prompt 2 reads your last 5 posts the way the post side does. It shows the 10 topics your posts are about.
- Prompt 3 compares the two lists and tells you what to fix.

It is not LinkedIn's model. LinkedIn uses its own fine-tuned open-source models, and this uses Claude. Treat the result as a close read of the same steps, not LinkedIn's actual output.

## Inputs

Put these files in the working folder, or paste them into the chat when asked.

- `profile.md`: your headline, About section, skills, experience (company, title, dates, description), education and the country you're in. Copy them from your profile page.
- `posts.md`: your last 5 posts, numbered 1 to 5, from the Activity section of your profile. If a post has a title or a video, add the title and the transcript. Add your country on the first line.
- `reader.md` (optional): the headline, About, skills and job titles of a person you want your posts to reach, such as a typical customer.

## Steps

1. Profile side. Start a fresh subagent that does not see `posts.md`. Give it Prompt 1 with `profile.md` pasted in. Save its reply as `profile-topics.md`.
2. Post side. Start a second fresh subagent that does not see `profile.md` or step 1. Give it Prompt 2 with `posts.md` pasted in. Save its reply as `post-topics.md`.
3. Compare. Run Prompt 3 with the TOPICS list from each file. Save the reply as `topic-check.md` and show it to the user.
4. Optional reader check. If `reader.md` exists, run Prompt 1 on it in a fresh subagent, then run Prompt 3 with the reader's list as List A. LinkedIn matches your posts against readers' profiles, so this is the closest check of who your posts can reach.
5. If a decision depends on the result, run steps 1 to 3 a second time. The topic wording shifts a little between runs.

Keep steps 1 and 2 apart. If one step sees the other's input, the two lists drift toward each other and the comparison means less.

Only suggest profile changes that are true for the user. If the posts cover something the profile doesn't, ask before adding it.

## Prompt 1: profile topics

```text
Below is a LinkedIn profile. Run the reader side of the match LinkedIn's engineers describe in "Profile Relevance: Boosting Feed Relevance with LLMs at LinkedIn" (LinkedIn Engineering Blog, November 9, 2026).

Step 1. Write a member prompt: a plain 2 to 4 sentence summary of the professional information in the profile. Use only the headline, About section, key skills, work history (companies, titles, dates, descriptions), education (schools, fields of study, degrees) and country. Leave out the name, gender, photo and anything personal.

Step 2. From that member prompt alone, list the top 10 professional topics this person would want to see posts about, ranked by how strongly the profile supports each one.

Rules:
- Each topic is 1 to 4 words and specific enough to tell whether a given post is about it ("SaaS free trials", not "business").
- Only topics the profile supports. Do not guess at interests it doesn't show.
- After each topic, name the profile parts it came from: headline, about, skills, work history, education or country.

Reply in exactly this format and nothing else:
MEMBER PROMPT: <2 to 4 sentences>
TOPICS:
1. <topic> (from: <parts>)
2. ...
10. <topic> (from: <parts>)

PROFILE:
[paste the headline, About, skills, experience, education and country here]
```

## Prompt 2: post topics

```text
Below are the last 5 LinkedIn posts by one author, plus the author's country. Run the post side of the match LinkedIn's engineers describe in "Profile Relevance: Boosting Feed Relevance with LLMs at LinkedIn" (LinkedIn Engineering Blog, November 9, 2026): read each post's text, plus its title and video transcript if it has them, and the author's country.

List the top 10 topics these posts are about, ranked by how many posts carry each topic and how central it is to them.

Rules:
- Each topic is 1 to 4 words and specific enough to tell whether a given post is about it ("SaaS free trials", not "business").
- Only topics the posts actually cover.
- After each topic, list the post numbers that carry it.

Reply in exactly this format and nothing else:
TOPICS:
1. <topic> (posts: <numbers>)
2. ...
10. <topic> (posts: <numbers>)

AUTHOR COUNTRY: [your country]
POSTS:
[paste your last 5 posts here, numbered 1 to 5]
```

## Prompt 3: compare

```text
Compare these two lists of 10 topics. List A is what a LinkedIn profile says this person cares about. List B is what their last 5 posts are about.

Match rule:
- SAME: the two name the same subject, even in different words or with one a bit narrower ("cold email" and "outbound email", "LinkedIn ads" and "LinkedIn ad targeting").
- NOT SAME: one is a whole field and the other is a topic inside it ("marketing" and "LinkedIn ads", "sales" and "cold email"). Related but different subjects are also NOT SAME ("cold email" and "cold calling").
- Each List A topic can be used in at most one SAME.

Go through List B one topic at a time before you count.

Reply in exactly this format and nothing else:
CHECK:
- <List B topic> | closest in List A: <topic> | SAME or NOT SAME
(one line for each of the 10 List B topics)
MATCHES: <number of SAME> of 10
MATCHED PAIRS:
- <List A topic> = <List B topic>
IN THE POSTS, MISSING FROM THE PROFILE:
- <List B topic>
IN THE PROFILE, MISSING FROM THE POSTS:
- <List A topic>
WHAT TO FIX:
<3 to 5 short lines. For each post topic missing from the profile, name the part of the profile where it would fit: headline, About, skills or a job description. Only suggest adding what is true for this person; if you can't tell, say to check. End with one line on whether the profile or the posts look like the odd one out.>

LIST A (profile):
[paste the TOPICS list from Prompt 1]

LIST B (posts):
[paste the TOPICS list from Prompt 2]
```
