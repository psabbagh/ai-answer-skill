# AI Answer

**To set it up, open Claude Code and paste this message:**

```text
Install the AI Answer plugin from https://github.com/psabbagh/ai-answer-skill
```

Claude Code is the **Code** tab in the Claude desktop app, or the `claude` command in your
terminal. The regular Claude chat can't install plugins.

Google now writes an AI answer at the top of many searches, and ChatGPT and Perplexity answer
questions people used to search for. If those answers name a competitor and not you, that
customer may never reach you. Type `/ai-answer`, paste your website, and it finds out whether
AI answers name your business for the questions your customers ask, why not, and what to
change. Then it drafts every fix for your yes, and checks again a few weeks later.

Free. No API keys, nothing to sign up for.

## 1. Set it up

**The easy way.** Open Claude Code and paste the message above. Claude runs the two install
commands below for you. When it's done, start a new session so the skill loads.

**Or type the two commands yourself.** In your computer's terminal, one at a time:

```bash
claude plugin marketplace add psabbagh/ai-answer-skill
```

```bash
claude plugin install ai-answer@ai-answer-skill
```

**In Codex instead.** In your terminal, one at a time:

```bash
codex plugin marketplace add psabbagh/ai-answer-skill
```

```bash
codex plugin add ai-answer@ai-answer-skill
```

Then start a new Codex session and type `$ai-answer https://your-website.example`.

## 2. Your first run

In a new session, type:

```text
/ai-answer https://your-website.example
```

It reads your site and asks four things: the name customers use, what you sell, where, and who
your best customers are. Then it writes the questions your customers ask before buying and
shows you the list to change.

## What it does

1. **The questions.** 10 to 15 questions in your customers' words, such as "how much does a
   water heater replacement cost in Brookfield". You add, remove or change any.
2. **The answers.** Claude runs every question through its own web search, marked clearly as a
   stand-in. Then you ask Google's AI Mode and ChatGPT five of the questions yourself, on your
   phone or computer, and paste what they say. It records who is named and who is named instead.
3. **Your site.** It reads it politely (it obeys robots.txt and waits a second between pages)
   and checks:
   - that the crawlers AI search uses can get in, kept apart from crawlers that only train models;
   - that no page hides itself from Google or forbids snippets;
   - that your text shows without JavaScript;
   - that your business details match the page;
   - that your phone and address agree everywhere;
   - which page answers which question.
4. **Your profile and listings.** With you, it checks your Google Business Profile, your reviews
   against the businesses named instead, and your listings on sites like Yelp and Bing Places.
5. **The report.** Fixes ranked biggest first, and a list of what it could not see.
6. **The fixes.** Each fix is drafted from your facts only. If it needs a fact it doesn't have,
   such as a price range, it asks you, and it won't go further until you answer. You see each
   change in full and say yes to that exact change.
   - If your site's files are on your computer, it makes the change, keeps a backup, and never
     publishes.
   - For everything else (Wix, Squarespace, Shopify, your Google profile, listings, review
     requests), you get the text to paste and where it goes.
7. **Again, later.** Three or four weeks after the fixes go live, it asks the same questions the
   same way and shows what changed.

## What it does not do

**It cannot make Google or ChatGPT name you.** Nobody outside those companies controls their
answers, and Google says no special file, markup or wording is needed or works. The fixes
improve what the engines draw on: pages that answer your customers' questions, a complete
profile, listings that agree, and a site they can read.

**It never changes anything without your yes, and never publishes.** It doesn't sign in
anywhere, post, send messages or edit a live website.

**Each answer is one look.** AI answers change from one search to the next and from place to
place. One question changing is weak evidence; a shift across many is stronger.

**Some things only you can see.** Firewall bot settings (such as Cloudflare's) and Search
Console's "Search generative AI" setting. The report always tells you to check them.

## What it needs

- Claude Code or Codex on your own computer.
- Python 3.9 or newer. The Python that comes with macOS works.

Each run is kept in `~/ai-answer/` (change it with `AI_ANSWER_HOME`).

## Works in

Tested on 2026-12-01.

| Host | What works |
|---|---|
| Claude Code | Installs from this repo and loads. The site checks, answer log, report and fixes ran end to end on a real website. |
| Codex | Installs from this repo with `codex plugin` and starts with `$ai-answer`. The site checks, report and an approved fix ran end to end on a test site. Claude's own search is not there, so the AI answers are the ones you check by hand. |
| Claude chat (claude.ai), ChatGPT | Not supported: it reads your site and changes files on your computer. |

## Uninstall

```bash
claude plugin uninstall ai-answer@ai-answer-skill
```

In Codex:

```bash
codex plugin remove ai-answer@ai-answer-skill
```

## For developers

The skill is in [`skills/ai-answer/`](skills/ai-answer/). Tests use only the standard library:

```bash
python3 -m unittest discover -s skills/ai-answer/tests
```

```bash
python3 -m unittest discover -s tests
```

## License

MIT. An independent tool, not made, reviewed or endorsed by Google, OpenAI, Perplexity or
Anthropic.
