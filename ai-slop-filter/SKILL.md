---
name: ai-slop-filter
description: Finds the 30 tells that make writing read as AI-generated and rewrites the draft so it sounds like a person wrote it, keeping what it says. Use when someone says "run the slop filter", "de-slop this", "does this sound like AI" or pastes a post, email, page or doc to clean up before it goes out.
license: MIT
---

# AI Slop Filter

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
