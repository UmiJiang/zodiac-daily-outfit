# Zodiac Daily Outfit

> Start each day with a sense of order and ritual.

[简体中文](README.zh-CN.md) · English

A small daily decision aid: a short horoscope reminder, a source-backed lucky color when available, one material, one detail, one outfit item and one everyday small item.

> Prefer the color checked on the day. Some daily colors appear only that morning. Treat tomorrow’s color as a preview and check again before heading out.

**v0.7.6-rc1 public preview**. Three independent rankings prioritize dated access, then specificity and repetition, with audience as a tie-breaker. Cross-agent validation is pending. Astrology is entertainment.

## Why I made this

I have been using and refining this skill for my own daily routine for two months. The aim is to spend less time deciding what to wear: let an agent narrow the choices, while leaving the actual styling to you.

My recommended setup is to include this skill in your agent's morning briefing, alongside your calendar and to-do summary, so the day's outfit inspiration is there when you start your day.

Try asking your agent:

> If you support scheduled tasks, add the skill’s text-only outfit suggestions to my daily 8 a.m. briefing, alongside my calendar and to-dos. Use my sun sign and city, and look up the date of each run.

Scheduling and notifications are provided by the host agent and require its support and your confirmation. Installing this skill does not enable automatic delivery. Two months of personal use describes the author's experience, not verified compatibility across agents or validation of this public release candidate.

## Try it

Load the **whole folder**, not just the text of `SKILL.md`, into an agent that supports local skills. The agent needs web access to check dated sources and weather. No API keys, account registration or background service are supplied or required by this package.

```text
Aries in Shenzhen today.
```

```text
Tomorrow, Scorpio, Hong Kong. I do not wear heels.
```

```text
Aries in Shenzhen today. Can I use the lucky color on a card holder?
```

Provide a sun sign and city for a short text brief. The date defaults to local today. Clothing preferences are optional.

## Installation

1. Obtain the release folder or ZIP and extract it as `zodiac-daily-outfit/`.
2. Import that folder using your agent's supported skill installation mechanism. Preserve `references/` beside `SKILL.md`; a single pasted Markdown file loses supporting resources.
3. Start a fresh conversation and ask the agent to use `zodiac-daily-outfit`. Verify the loaded version is `0.7.6-rc1` and ask the sample request above.
4. On hosts without skill support, attach the full folder if supported and explicitly ask the agent to read the entrypoint and routed references. This fallback has not been compatibility-tested.

Repository: [UmiJiang/zodiac-daily-outfit](https://github.com/UmiJiang/zodiac-daily-outfit). Download the whole repository, then rename the extracted directory to `zodiac-daily-outfit` to match the skill identifier. The folder name and skill identifier are both `zodiac-daily-outfit`. Consult your host's official installation documentation. Never assume a Markdown upload automatically installed every reference.

## How it chooses

- Resolve a single absolute target date.
- For every date try daily colors, then weekday-rotated weekly sources, then monthly fallback. Skip known repeated families. Separate sessions may repeat.
- Keep fortune, color and weather selection independent. Check the horoscope's own date and sign; an unrelated sidebar cannot prove its year.
- Choose one suitable everyday item. If no direct recommendation fits, prioritize practical help with the action, then daily needs, then a visible styling connection. Compare everyday objects with accessories, considering ease of access, weight and garment shape.
- Choose menswear, womenswear or unrestricted (default). A single touch of the color is enough, even on a card holder inside a bag. No full outfit is required.

[Source policy and release gaps](docs/source-policy.md) · [Example and acceptance cases](docs/examples.md)

## What is included

`SKILL.md` is the English runtime entrypoint. `references/` contains the Chinese source policy, matching rules, clothing, shoes, bags, materials, details, colors and everyday-item catalogs. Agents need to read these Chinese references; English-only execution has not been tested. The English README does not imply every catalog is translated.

There is no bundled source article archive, private wardrobe, user screenshot, generated reference image or user profile. Published rankings are explicitly separated from pending candidates; see [source evidence](docs/source-evidence.md). Full source article reproduction and commercial reuse rights are not granted by this repository.

## Validation and compatibility

Run with Python 3, no extra packages:

```sh
python3 scripts/validate_package.py
```

This checks structure, local links, private-path leakage and ranking metadata. It does not fetch websites, prove runtime compliance. See [validation report](docs/validation.md) for actual results. No universal agent compatibility, identical output or zero-repeat guarantee is claimed. The source selector is an instruction workflow, not an enforced shared data service.

## Contribute and license

See [CONTRIBUTING](CONTRIBUTING.md). Report source/date failures with the rule version and actual URLs, without private information.

Original content in this project is licensed under [MIT](LICENSE). Existing third-party MIT attribution remains in [THIRD_PARTY_NOTICES](THIRD_PARTY_NOTICES.md). Public source websites retain their own terms.

Structure references: [Agent Skills specification](https://agentskills.io/specification), [Anthropic skills](https://github.com/anthropics/skills), [Vercel Agent Skills](https://github.com/vercel-labs/agent-skills). These are documentation references, not endorsements or dependencies.
