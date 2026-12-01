---
name: zodiac-daily-outfit
description: Give concise daily outfit inspiration for a sun sign, city and date, with source-backed lucky colors and weather-aware styling. Offer text by default or an optional two-look image without people.
license: MIT
metadata:
  version: 0.6.2-rc1
---

# Zodiac Daily Outfit

Use broad internal catalogs to return a small, practical result. Astrology is entertainment, not a scientific forecast. Do not calculate charts, scores or lucky numbers.

## Inputs and modes
Require sun sign and city. Default to the city's local today; resolve tomorrow or another date to an absolute date before searching. Ask only about ambiguity. Preferences are optional; do not require photos, birth time, body measurements or a wardrobe inventory.

Offer two modes on first use: **text (default)** saves output tokens and lets the user style the items; **image** adds one magazine-style board with two complete outfits, no people. Images require an available host tool and may consume extra credits or incur fees. A direct image request selects image mode. Otherwise deliver text without waiting for a mode answer, and mention the image option once. Reuse the conversation's mode; do not claim cross-session memory. See [profile](references/profile.md).

## Select evidence first
Read [source policy](references/source-registry.md) and [candidate data](references/source-candidates.json) before source selection. This policy is authoritative for routing and ranking; research notes and chat history are not runtime authorities.

**Every target date, including tomorrow: traverse the published daily-color ranking in order. Stop at the first eligible source explicitly covering that date. Only after every daily source fails, traverse the weekly-color ranking for a period covering that date. Label weekly fallback as weekly reference.** Never start tomorrow at weekly colors, rotate authors for novelty, or treat yesterday's color as tomorrow's.

Daily and weekly color rankings are separate, versioned lists in the candidate data. Version `2026-12-01.1` publishes a verified subset: daily `prem → xiaomeng → mitaki`; weekly `prem → shiitake → xiaomeng → susyn → eight`. Follow each author's fixed channel order in the source policy. Counts are directly checked public official-account snapshots; rounded displays remain approximate. This is not an exhaustive global popularity ranking or an accuracy ranking. Pending candidates are not runtime fallbacks. A missing/null ranking is a configuration error; the supplied version has nonempty rankings and must actually query them. Source samples prove color capability, not freshness for the target date.

Fortune text has its own editorial order in the source policy. Select the first eligible source, then summarize its first applicable concrete action within 50 Chinese characters (or a similarly short sentence in the user's language). Retain its object and action; do not combine authors or substitute generic reassurance. Colors are separately sourced, not inferred from the reminder. A color in a daily page’s explicitly weekly theme remains weekly; source-page frequency does not override field scope. Verify dates in the relevant horoscope body or its metadata, not unrelated sidebar dates. Keep concise evidence records in the conversation; never reconstruct unperformed searches.

## Select recommendations
Read [matching rules](references/matching-rules.md) and the relevant tables via [catalog](references/catalog.md). Read [everyday items](references/everyday-items.md) for the small-item field and [colors](references/colors.md) for naming.

Filter explicit exclusions, weather and known context first. Choose fabric and detail independently; then check compatibility. Name one common fabric category, optionally one attribute, rather than only "lightweight". Do not make fixed keyword pairs such as gentleness = cotton + stripes, or caution = stripes. Unknown preferences neither prohibit ordinary items nor imply ownership or habits.

Return one hero item from clothing, footwear, bags or wearable accessories, and one suitable everyday small item. Bags belong to the outfit pool. Direct author recommendations still require practical suitability: a household jewelry box or incense is not a default portable item. After rejecting a source item, consider candidates supported by the action, known context or preferences; only report unavailable if none is reasonable. Do not invent an activity to justify an item. Editorial associations are allowed but must not be described as expert prescriptions or proven effects.

## Text output
Use the user's language. Default Chinese labels:

**{absolute date} · {city} · {sign}**
天气：{target-date weather; distinguish range, current and night values; unknown stays unknown}。
今日运势：{one concrete short sentence; label weekly fortune if used}。

| 项目 | 今日建议 |
|---|---|
| 开运颜色 | 主选：{source color, optional approximate HEX}；备选：{common parent color family} |
| 面料质地 | {one common material/category and optional attribute} |
| 图案细节 | {one understandable detail} |
| 开运穿搭 | {one accurate hero-item category} |
| 开运小物 | {one suitable item; alternate only if needed} |

The backup is a clothing substitute, not another lucky color or a required pairing. Label weekly fallback and unverified fields. Necessary source attribution and host citation rules apply; otherwise keep research logs out of the compact result. Text mode does not expand into a complete outfit.

## Image output and verification
Reuse the selected evidence and recommendations. Read [image instructions](references/outfit-image.md) and [styling coordination](references/styling-coordination.md). Produce one image with two complete, coherent, person-free outfit collages and readable labels for color, fabric, detail, hero item and small item. Additional garments complete the looks; they are not new lucky items or colors.

Translate weather into actual garment thickness, coverage and layers. Inspect the generated image: a shirt must not be labeled a jacket; labels and arrows must point to the right items. Repair inconsistencies before delivery. If no image tool is available, return text and optionally a generation brief; do not claim an image exists. If visual inspection is unavailable, mark the image as an unchecked draft.

Before delivery use [execution check](references/execution-check.md). Distinguish structural validation, fixture testing, live execution and cross-agent testing. Stable rules do not guarantee identical model wording, fetched pages or pictures. Do not promise zero monthly repetition, create a backend, save personal data, schedule jobs or publish externally without authorization.
