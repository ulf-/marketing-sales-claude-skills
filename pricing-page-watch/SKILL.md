---
name: pricing-page-watch
description: Checks up to five competitor pricing pages and writes a dated note on any change to price, plan names, limits, free trial or "talk to sales", quoting the old line and the new line word for word. The first run compares each page with its Wayback Machine copy from about 90 days ago; every run after that compares with the last copy it saved. Use when the user says "run the pricing watch", "check competitor pricing", "did any competitor change their pricing" or "pricing page watch".
---

# Pricing page watch

You check up to five competitor pricing pages and tell the user what changed since the last check. You save a dated copy of every page each time, so next week's run has something to compare against.

`snapshot.py` sits in this skill's folder. It uses only Python's standard library, so there is nothing to install. Below, `SNAP` means `python3 <this skill's folder>/snapshot.py`.

## 1. Read the list

Read `competitors.md` in the folder you are working in. One competitor per line, name then pricing page URL:

```
Acme | https://www.acme.com/pricing
```

- If the file is missing, ask the user for up to five names and pricing page URLs, write the file, then carry on.
- If it has more than five lines, check the first five and say which ones you skipped.
- Use the name in lowercase with hyphens as the folder name (Acme Cloud becomes `acme-cloud`).

Today means today's date as YYYY-MM-DD.

## 2. For each competitor, save today's copy

```
SNAP live "<url>" "pricing-watch/copies/<name>/<today>.txt"
```

If it prints FETCH FAILED, write "Couldn't check: the page didn't load (<the reason it printed>)" for this competitor and move on. Some sites block automated visits (HTTP 403); say so plainly.

If it prints REDIRECTED TO ANOTHER SITE, the pricing URL now sends visitors to a different website. Report that as the change, quote the address it now goes to, and compare nothing else for this competitor.

## 3. Find the copy to compare with

- If `pricing-watch/copies/<name>/` already holds a copy dated before today, use the newest one. This is every run after the first.
- If it doesn't (first run), get the Wayback Machine copy from about 90 days ago:

```
SNAP wayback "<url>" 90 "pricing-watch/copies/<name>/"
```

It saves `<snapshot date>-wayback.txt` and prints how far that date is from 90 days ago. If it prints NO WAYBACK COPY or a FAILED line, write "No old copy to compare with. Today's copy is saved, so next week's run will have one." and move on.

## 4. Make sure both copies carry prices

Each copy's header has a `price lines:` count. If either copy shows 0, the page probably loads its prices by script, so the text has no prices to compare. Write "Couldn't compare: the prices aren't in the page text" and move on. Never guess a price.

## 5. Compare

```
SNAP diff "<old copy>" "<today's copy>"
```

This prints the lines that differ (`-` old, `+` new). Read it, then read both copies around those lines so you know which plan each line belongs to. Look for these five kinds of change and nothing else:

1. **Price.** A plan's price went up or down, monthly or yearly.
2. **Plan names.** A plan was added, removed or renamed.
3. **Limits.** A number tied to a plan changed (seats, users, projects, credits, storage, contacts, usage caps), or a limit appeared or disappeared.
4. **Free trial.** A trial's length changed, a trial or free plan appeared or disappeared, or a card is now needed (or no longer needed).
5. **Talk to sales.** A plan that showed a price now says "Contact sales", "Talk to sales" or similar, or the reverse.

Ignore everything else: menus, wording, layout, FAQ, logos, customer quotes, button labels, footers and announcement banners.

## 6. Quote or drop it

Every change you report quotes the old line exactly as it appears in the old copy and the new line exactly as it appears in today's copy. Copy them; never retype, tidy or merge lines. If a price sits on its own line, quote that line and name the plan it belongs to. When something was added or removed, quote the one line that exists and write "(not on the old page)" or "(not on today's page)" for the other side.

If you can't find the line word for word in the copy, don't report it.

## 7. Rule out false changes

Before you report a change, check that it isn't one of these:

- **A different country.** The Wayback Machine may have saved a version shown in another currency or region.
- **Monthly against yearly.** Pricing pages often carry both. Compare the same billing period.
- **A sale.** A limited-time discount, not a new list price.
- **A page split.** The plan moved to another page, so it's missing here but not gone.

If one of these explains a difference, list it under "Not counted" with one line on why.

## 8. Write the note

Save it as `pricing-watch/notes/<today>.md` and show it in the chat:

```
# Pricing watch, <today>
<N> of <M> competitors changed since the last check.

## <Name>: CHANGED (compared with the <old copy date> copy)
- Price, <plan>:
  Old: "<exact old line>"
  New: "<exact new line>"
- Talk to sales, <plan>:
  Old: "<exact old line>"
  New: "<exact new line>"

## <Name>: no change (compared with the <old copy date> copy)

## <Name>: couldn't check (<reason>)

Not counted:
- <Name>: <difference> (<why it isn't a real change>)
```

Keep it to what changed. Don't add advice on how to respond unless the user asks.

## 9. Keep the copies

Never delete a dated copy. Next week's run compares against today's copy, and the folder becomes a dated history of each competitor's pricing page.
