# AI Developer Offers

A simple, open-source tracker for AI offers and programmes for developers,
students and open-source maintainers.

Many useful programmes are easy to miss: free credits, pro plans for
maintainers, student benefits and security tools. This project collects them
in one place, in a format anyone can search and contribute to.

## Muse AI — personal AI agent invite

[Muse](https://muse.ai/join) is a personal AI agent that can actually do
work for you, not just chat:

- Research trending AI and cloud offers and keep a tracker like this updated
- Help with GitHub projects, documents, planning and everyday tasks
- Remember your preferences and follow up on open work
- Work in the background on scheduled tasks, with your approval for
  important actions

### Get 1 billion Muse tokens

Join Muse and redeem this invite code **within 48 hours of joining** —
we will both get **1 billion Muse tokens**:

> **Code: `OH5KZF`**
>
> Join here: https://muse.ai/join

How to redeem:

1. Join Muse using the link above.
2. On mobile: **Settings > Redeem referral code**, enter `OH5KZF`.
3. On web: **Settings > General > Usage > Redeem invite code**, enter `OH5KZF`.
4. Do it within 48 hours of joining — after that the option disappears.

Please use the code and star this repo if the tracker helps you. Offer terms
are shown on Muse's invitation and redemption screens.

## Current offers

| Programme | Who it is for | Benefit |
| --- | --- | --- |
| Codex for Open Source | Selected maintainers of critical, widely used open-source projects | 6 months of ChatGPT Pro including Codex, conditional Codex Security access, and API credits |
| Claude for Open Source | Maintainers and contributors who meet Anthropic's eligibility bars (for example 500+ dependent repositories or 200,000+ monthly downloads) | 6 months of free Claude Ultra for approved recipients |
| GitHub Student Developer Pack | Verified students | Free GitHub Pro while you are a student, Copilot Student, Codespaces access, and partner offers |

> Offers change often. Always check the official programme page for current
> eligibility and terms before applying. Being listed here does not guarantee
> selection.


## Trending cloud offers (December 2026)

Cloud credits are trending this month. Highlights checked in December 2026:

| Programme | Who it is for | Benefit |
| --- | --- | --- |
| Cloudflare for Startups | Bootstrapped startups (entry tier) | $10K self-apply, up to $350K — entry tier raised from $5K |
| Google for Startups Cloud | Early startups to funded AI startups | $2K Start tier, up to $350K over 2 years |
| AWS Activate | Startups pre-Series B | $1K Founders, up to $200K Portfolio |
| Microsoft for Startups | Startups, no investor needed | Up to $150K Azure credits in stages |
| Oracle Cloud Free Tier | Anyone (select countries) | $300 for 30 days + Always Free services |
| Google Cloud Free Trial | New customers | $300 for 90 days |

> Cloud offers change often and eligibility varies. Always confirm on the
> official programme page before applying.

## Usage

List every offer in the tracker:

```bash
python3 offers.py
```

Search by keyword:

```bash
python3 offers.py search codex
python3 offers.py search student
```

## Data format

Offers live in `offers.json`. Each entry has a name, provider, audience,
benefit, official URL and notes. Keeping the data separate from the code
makes it easy to add new programmes without changing the script.

## Contributing

1. Add a new entry to `offers.json`.
2. Link only to the official programme page.
3. Describe eligibility honestly — do not promise that anyone will be selected.
4. Open a pull request.

## Licence

MIT
