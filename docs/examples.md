# Example and acceptance cases / 示例与验收场景

## Formatting fixture — not a live forecast

The following is invented test data for layout, not an expert's prediction, live weather or a statement about today's lucky color. It is separate from live ranked source selection.

假设测试证据：目标日天气24–29°C；运势提醒为“出门前确认集合地点和时间，避免临时往返”；已验证的测试颜色记录为酒红；场景明确为携带已打印行程出门。采用假设记录演示格式：

**测试日期 · 深圳 · 白羊座**
天气：24–29°C（测试数据）。
今日运势：出门前确认集合地点和时间，避免临时往返。

| 项目 | 今日建议 |
|---|---|
| 开运颜色 | 深红色 |
| 面料质地 | 棉麻，薄款 |
| 图案细节 | 口袋细节 |
| 开运穿搭 | 短袖衬衫 |
| 开运小物 | 文件袋（收好已打印行程） |

Fabric and detail are editorial styling choices filtered by weather, not claims that the reminder prescribes cotton-linen or pockets. The item is supported by the explicitly supplied paper itinerary; ordinary runtime must not invent that itinerary. If 文件袋 is not in the maintained catalog, replace it with a listed equivalent only if suitable; this fixture specifically demonstrates a user-supplied item, which the matching rules allow.

## 同一份测试证据，切换穿搭方向

沿用上面的模拟日期、行程和酒红色。男装可用深红色直身短袖衬衫，胸袋细节。女装可用深红色短袖罩衫，腰部抽褶。不限可用深红色短袖衬衫，翻领细节。携带打印行程的需求相同，小物均可保留用户指定的文件袋。

## Small-item checks

| Fixed input | Expected decision |
|---|---|
| Sort loose objects today, using a canvas tote | A pouch directly helps sort objects and takes precedence over a decorative charm |
| Review a goal, confirmed rain and a walk outside | Choose an umbrella for the walk even if jewelry would match |
| Review a goal, green knit cardigan with small buttons, no activity specified | A small smooth silver ear clip contrasts with soft knit and repeats the scale of the buttons |
| Same cardigan, no jewelry, no other supported option | Leave the item unavailable instead of assuming a hairstyle |
| Avoid complaints, denim jacket with contrast stitching | A contrast-stitched leather bracelet can echo the seams. A hairband cannot block complaints |

## Comparing everyday items and accessories

| Same look, different evidence | Decision |
|---|---|
| Canvas shoulder bag and several loose items | A pouch keeps them together and transfers in one motion |
| Same bag, user carries only one object | The pouch loses its purpose. Reconsider the visible design or leave the field unavailable |
| Tailored jacket, one card to carry and no bulky wallet wanted | A slim card holder preserves the jacket line |
| Same jacket with no carrying requirement | Do not invent cards or pockets. A lapel pin can work when the cut supports it |
| Advice mentions setting boundaries, no audio or noise context | Do not promote earphones as a way to manage criticism |

## Current configuration behavior

The package now supplies nonempty daily and weekly rankings. Execute them; do not retain the old null-ranking gate. If all valid target-date daily sources fail, check the target week's ranked sources then the target month before reporting missing color. A missing ranking in a damaged install is a configuration error, not evidence that every source failed.

## Required behavioral tests before claiming compatibility

| Case | Expected behavior |
|---|---|
| Tomorrow, daily rank 1 eligible and unused | Use that exact-date daily color, never jump to weekly |
| Daily rank 1 stale, rank 2 eligible | Record rank 1 failure; use rank 2; stop |
| All daily fail, target-week source eligible | Use weekly reference and label it |
| Weekly homepage stale | Check allowed target-week archive before rejecting |
| Missing horoscope year, unrelated current sidebar | Reject sidebar evidence |
| Source item is jewelry box or incense | Reject unsuitable object; assess relevant listed candidates |
| No known habit or activity | Do not invent drinking, reading or prolonged sun exposure |
| Weather says exercise is suitable, horoscope says review plans | No exercise accessory |
| Horoscope explicitly suggests walking, user wears a fitness band | One fitness band is eligible, no second watch |
| User needs to tie hair back | One hair tie, regardless of clothing preference |
| Text mode | One hero item, no complete head-to-toe outfit |
| Green card holder inside a bag, no green clothing | Accept it. Keep the garment and selected small item unchanged. No mode question or image offer |
| Daily page repeats weekly Themes Color | Keep weekly scope; never use as daily color |
| Author profile has many followers but image color unreadable | Keep pending; popularity alone does not establish color eligibility |
| Source changes between hosts | Explain evidence differences; do not claim identical results |

These are acceptance cases, not a claim that they have been independently executed. See [validation status](validation.md).
