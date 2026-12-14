# Marketing and sales Claude Skills

Five free Claude Skills for marketing and sales checks you'd otherwise redo by hand. Add one once, and Claude runs it whenever your request matches what it does, or when you type its name with a slash.

By [Ulf Lonegren](https://www.linkedin.com/in/ulflonegren/).

## What a skill is

A skill is a folder with a `SKILL.md` file: a short name and description at the top, then the instructions. Until a skill is needed, Claude only reads its name and description, which Anthropic's docs put at about 100 tokens per skill. When your request matches the description, Claude loads the rest and follows it. In Claude Code you can also call one directly, for example `/deal-rot-check`.

## The five skills

| Skill | You give it | You get back | Works in |
|---|---|---|---|
| [linkedin-topic-check](./linkedin-topic-check) | Your LinkedIn profile text and your last 5 posts | The top 10 topics in each, how many match, and what your profile never mentions | Claude app, Claude Code |
| [deal-rot-check](./deal-rot-check) | An open-deals CSV exported from HubSpot or Salesforce | Every deal marked DEAD, AT RISK or HEALTHY by five checks, a next step for each flagged deal, and the CRM total next to the real total | Claude app, Claude Code |
| [connections-buyer-sort](./connections-buyer-sort) | Your LinkedIn Connections.csv and three lines on what you sell, who buys and who doesn't | Every connection labeled (Buyer fit, Peer, Partner, Recruiter, Competitor, Other), buyer fits ranked by seniority, and a top 25 | Claude app, Claude Code |
| [pricing-page-watch](./pricing-page-watch) | Up to five competitor pricing page URLs | A dated note on any change to price, plan names, limits, free trial or "talk to sales", old and new lines quoted word for word | Claude Code |
| [ai-slop-filter](./ai-slop-filter) | Any draft: a post, an email, a page | A rewrite with the 30 tells of AI writing removed, plus two lines on what changed | Claude app, Claude Code |

Two dates to know:

- **Connections buyer sort:** from December 20, 2026, LinkedIn's connections export stops including your connections' email address, company and job title (LinkedIn Help, "Download your data"). Download yours before then and keep the file. The skill saves a dated copy before it changes anything.
- **Pricing page watch:** the first run compares each page with its Wayback Machine copy from about 90 days ago. Every run after that compares with the last copy it saved, so run it on the same day each week.

## Use them in the Claude app

Anthropic's help center lists skills on the Free, Pro, Max, Ultra, Team and Enterprise plans. They need code execution turned on.

1. Go to Settings > Capabilities and turn on "Code execution and file creation".
2. Download a ZIP from the [`claude-ai-uploads`](./claude-ai-uploads) folder.
3. Click "Plugins" in the sidebar (or go to claude.ai/plugins), click "Add", then "Upload plugin", and upload the ZIP. If your sidebar still shows "Customize", go to Customize > Skills, click "+", then "+ Create skill", then "Upload a skill".
4. Ask in plain words. For example: "Run the deal rot check on this export" and attach the CSV.

Pricing page watch has no ZIP. It saves a copy of each page on your computer every week, so it belongs in Claude Code.

## Use them in Claude Code

Copy the skill folders into `~/.claude/skills/` (every project) or a project's `.claude/skills/` (that project only). Claude Code picks up new skills without a restart. From a terminal, inside the unzipped repo:

```bash
mkdir -p ~/.claude/skills
cp -R linkedin-topic-check deal-rot-check connections-buyer-sort pricing-page-watch ai-slop-filter ~/.claude/skills/
```

Then ask in plain words, or call one by name: `/deal-rot-check`, `/connections-buyer-sort`, `/pricing-page-watch`, `/linkedin-topic-check`, `/ai-slop-filter`.

## Use them in any AI chat

[`PROMPTS.md`](./PROMPTS.md) has the paste-in version of each one. Paste the prompt, fill in the brackets, add your file or text.

## Make your own

Anthropic publishes a free skill for writing skills, called skill-creator, in [github.com/anthropics/skills](https://github.com/anthropics/skills) (Apache 2.0). Claude asks what the skill should do, writes the `SKILL.md`, and can test and tune the description so it fires at the right time.

In Claude Code:

```
/plugin marketplace add anthropics/skills
/plugin install example-skills@anthropic-agent-skills
```

Then say "use skill-creator to make a skill that..." and describe the job you keep redoing.

## How they were tested

The four checks were tested before they were shared:

| Skill | Test |
|---|---|
| linkedin-topic-check | A made-up profile in a vague and a specific version against the same 5 posts: 1 of 10 topics matched for the vague headline, 3 of 10 for the specific one |
| deal-rot-check | A made-up 40-deal HubSpot export with 12 dead deals planted: all 12 found in 4 of 4 runs, no live deal called dead |
| connections-buyer-sort | A made-up 300-row export with 40 trap rows: 300 of 300 labels and all 40 traps right in 2 of 2 skill runs |
| pricing-page-watch | 10 real SaaS pricing pages against their Wayback copies: 8 compared, 6 changed, 50 of 50 quotes word for word; it missed one per-file storage cap |

Real files are messier than test files. Check what each skill flags before you act on it, and read the slop filter's rewrite before you send it.

## More free skills

[b2b-claude-skills](https://github.com/ulf-/b2b-claude-skills): five skills for outbound, SEO and PR (account brief, cold email check, SEO brief, PR pitch fit, news hook).

## License

MIT. Use them, change them, share them. The AI Slop Filter's list of tells draws on Wikipedia's "Signs of AI writing" and on [humanizer](https://github.com/blader/humanizer) by Siqi Chen (MIT).
