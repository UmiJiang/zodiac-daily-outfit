# Contributing / 贡献说明

Keep the internal catalog broad and the user output short. Use everyday names, merge synonyms, and do not add fixed horoscope-keyword-to-fabric pairs.

For a source addition, provide its original public URL, author identity, actual daily/weekly color examples with dates, and evidence of the official follower count with observation date. Separate author followers from publisher followers. Do not submit full copyrighted horoscope articles or private account exports.

来源排名只维护在 `references/source-candidates.json`，运行规则只维护在 `references/source-registry.md`。更新榜单必须给出证据和版本；不能仅因抓取方便改变顺序。修改后同步中英文说明与验证记录。

For a bug report include: package version, target absolute date/timezone, sign/city, text/image mode, expected rule, actual result, visited source URLs and their displayed dates. Redact personal information and credentials. A source-selection report should distinguish original accesses from later rechecks.

Run `python3 scripts/validate_package.py` before submitting. Behavioral or cross-agent claims require actual recorded runs; static checks do not establish them. Preserve third-party notices for adapted content.
