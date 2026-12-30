# 选源记录与复核

当前顺序只读 [JSON](../references/source-candidates.json)，运行按 [来源标准](../references/source-registry.md)。[早期证据](source-evidence.md)中的粉丝榜已归档。

2026-12-29 深圳时间，白羊座取样。日色第一档有[小孟的署名栏目](https://health.tvbs.com.tw/life/368408)和 [RSK 第二页](https://www.rsk.co.jp/horoscope/2nd.php)，均读到目标日及明确色名，按已核受众破同分。Prem 的日、周、[月](https://www.premastrologer.com/monthly-forecast.html)页面此次仅返回八月，证实栏目有月色，不能用于十二月。周色依次按可定位的[当周归档](https://shiitakeuranai.jp/weekly-horoscope/2026-12-28/aries/)、[上周署名文章](https://gingerweb.jp/trend/article/lifestyle/20261221-lucky-coloritem-221)、需读取社媒或节目、过期滚动页分档。末档中 Susyn 只有周主题色，排在明确幸运色之后。以上是小样本编辑判断，长期可用率和重复率未知。下次维护比较同一批日期的可读天数、具体建议及重复色系，再更新版本。

## 可复核选择

在包根运行 `python3 scripts/select_color.py`，通过标准输入传入 JSON。下例为模拟数据。

```json
{"date":"2026-12-30","sign":"aries","history":[],"checks":{"daily/xiaomeng":{"failure":"目标日不可读，已重试"},"daily/mitaki":{"scope":"daily","sign":"aries","start":"2026-12-30","end":"2026-12-30","verified":true,"color":"酒红色","family":"红色","url":"https://example.org/test"}}}
```

按 next_check 逐个补入作者结果，再以完整输入重跑。仅同作者渠道核查完毕后填 failure。成功项的起止日为适用日，含首尾。周色用实际周范围，月色用自然月。family 用统一中文大色系，如“蓝色”，不能归类时用规范主色名。可选 shade 只填深或浅。对外只用 display_color。history 只放可见的其他日期成功结果。脚本不抓网页，作者、渠道、日期证据和色名翻译由执行者先核实。没有 Python 时沿用同一书面算法。

提前查询时在选择器输入设 `"preview": true`，保留结果中的标记。当天重查用全新 checks，设 `"preview": false`。同星座同日期只保留最新一条，未来预览不占用今天的色系。若今天更新后与明天预览撞色，比较两日时重新选明天。
