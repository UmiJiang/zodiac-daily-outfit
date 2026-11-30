# Source policy / 来源政策

The runtime authority is [source-registry](../references/source-registry.md), with [candidate data](../references/source-candidates.json). Do not maintain another ranking in this document.

统一流程：锁定目标日 → 已发布日色榜依序核对 → 全部不合格才查覆盖目标日的周色榜 → 首个合格即采用。今天与明天无路线差别。周色注明参考，不保证每天变化。

There are separate rankings for daily colors and weekly colors. Each is ordered by verified follower counts for an identified official author account; unknown counts stay unranked. Media audiences are not silently attributed to an astrologer. A fixed ranking must be published as a versioned maintenance change, never improvised by the executing agent.

当前两个 `published_rankings` 都为 `null`，表示未发布，不是空榜，也不是全部来源已查失败。候选涵盖中文、日文及英文作者；候选身份、颜色能力与粉丝证据的完成状态分别记录。粉丝量不等于预测准确度。

Before live color coverage can be claimed:

1. Verify eligible authors actually publish explicit daily or weekly colors.
2. Record the official account, platform, count, evidence URL and observation date.
3. Publish both ordered lists and their evidence/version, resolving ties by source ID.
4. Test exact-date daily selection, tomorrow's daily selection, weekly fallback, unreadable sources and missing metadata across supported hosts.

运势榜是另一个暂定编辑顺序，不冒充粉丝色榜或准确率榜。日运与日色各自验证日期，不从同页无关栏目取年份。运行证据是实际访问记录，不能补写从未查询的来源。

Stable instructions help consistency; they cannot make changing webpages or language-model styling deterministic. Strict result identity requires shared input evidence and an enforced selector, neither of which this release supplies as a hosted service.
