# Zodiac Daily Outfit

> Start each day with a sense of order and ritual.

[简体中文](README.zh-CN.md) · English

A small daily decision aid: a short horoscope reminder, a source-backed lucky color when available, one material, one detail, one outfit item and one everyday small item. An optional image mode presents two complete, person-free outfits on one magazine-style board.

**Status: v0.6.2-rc1, public preview. Not yet independently validated across agents.** Version 2026-12-01.1 publishes a verified subset: three daily-color authors and five weekly-color authors, ordered by checked official-account audience snapshots. Other candidates remain pending. Source freshness must still be checked for each target date; coverage is not guaranteed. Astrology content is entertainment.

## Why I made this

I have been using and refining this skill for my own daily routine for two months. The aim is to spend less time deciding what to wear: let an agent narrow the choices, while leaving the actual styling to you.

My recommended setup is to include this skill in your agent's morning briefing, alongside your calendar and to-do summary, so the day's outfit inspiration is there when you start your day.

Try asking your agent:

> If you support scheduled tasks, add the skill’s text-only outfit suggestions to my daily 8 a.m. briefing, alongside my calendar and to-dos. Use my sun sign and city, and look up the date of each run.

Scheduling and notifications are provided by the host agent and require its support and your confirmation. Installing this skill does not enable automatic delivery. Two months of personal use describes the author's experience, not verified compatibility across agents or validation of this public release candidate.

## Try it

Load the **whole folder**, not just the text of `SKILL.md`, into an agent that supports local skills. The agent needs web access to check dated sources and weather. No API keys, account registration or background service are supplied or required by this package.

```text
Today, Aries, Shenzhen. Text only.
```

```text
Tomorrow, Scorpio, Hong Kong. I do not wear heels.
```

```text
Use image mode for the same recommendations: two person-free outfits on one board.
```

Required inputs: sun sign and city. Date defaults to local today. Preferences are optional. Text is the default; image mode requires a host image tool and may cost extra credits. The package contains instructions, not an image service.

## Installation

1. Obtain the release folder or ZIP and extract it as `zodiac-daily-outfit/`.
2. Import that folder using your agent's supported skill installation mechanism. Preserve `references/` beside `SKILL.md`; a single pasted Markdown file loses supporting resources.
3. Start a fresh conversation and ask the agent to use `zodiac-daily-outfit`. Verify the loaded version is `0.6.2-rc1` and ask the sample request above.
4. On hosts without skill support, attach the full folder if supported and explicitly ask the agent to read the entrypoint and routed references. This fallback has not been compatibility-tested.

Repository: [UmiJiang/zodiac-daily-outfit](https://github.com/UmiJiang/zodiac-daily-outfit). Download the whole repository, then rename the extracted directory to `zodiac-daily-outfit` to match the skill identifier. The folder name and skill identifier are both `zodiac-daily-outfit`. Consult your host's official installation documentation. Never assume a Markdown upload automatically installed every reference.

## How it chooses

- Resolve a single absolute target date.
- For **today, tomorrow or another date**, try daily-color sources in the published ranking; only after all fail, try ranked weekly sources covering the target date.
- Keep fortune, color and weather selection independent. Check the horoscope's own date and sign; an unrelated sidebar cannot prove its year.
- Apply weather, explicit preferences and practical use to a broad catalog, then return few choices. A household jewelry box does not qualify merely because a horoscope recommends it.
- Preserve the source color; the backup is its common color family. Do not turn two colors into a mandatory pairing or a week color into a fresh daily prediction.

[Source policy and release gaps](docs/source-policy.md) · [Example and acceptance cases](docs/examples.md)

## What is included

`SKILL.md` is the English runtime entrypoint. `references/` contains the Chinese source policy, matching rules, clothing, shoes, bags, materials, details, colors and everyday-item catalogs. Agents need to read these Chinese references; English-only execution has not been tested. The English README does not imply every catalog is translated.

There is no bundled source article archive, private wardrobe, user screenshot, generated reference image or user profile. Published rankings are explicitly separated from pending candidates; see [source evidence](docs/source-evidence.md). Full source article reproduction and commercial reuse rights are not granted by this repository.

## Validation and compatibility

Run with Python 3, no extra packages:

```sh
python3 scripts/validate_package.py
```

This checks structure, local links, private-path leakage and ranking metadata. It does not fetch websites, test image quality or prove runtime compliance. See [validation report](docs/validation.md) for actual results. No universal agent compatibility, identical output or zero-repeat guarantee is claimed. The source selector is an instruction workflow, not an enforced shared data service.

## Contribute and license

See [CONTRIBUTING](CONTRIBUTING.md). Report source/date failures with the rule version and actual URLs, without private information.

Original content in this project is licensed under [MIT](LICENSE). Existing third-party MIT attribution remains in [THIRD_PARTY_NOTICES](THIRD_PARTY_NOTICES.md). Public source websites retain their own terms.

Structure references: [Agent Skills specification](https://agentskills.io/specification), [Anthropic skills](https://github.com/anthropics/skills), [Vercel Agent Skills](https://github.com/vercel-labs/agent-skills). These are documentation references, not endorsements or dependencies.
