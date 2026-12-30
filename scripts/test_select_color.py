import unittest
from datetime import date, timedelta
from select_color import DATA, select


def sample(scope, family, start="2026-12-28", end="2027-01-03"):
    return dict(scope=scope, sign="aries", color=family, family=family,
                start=start, end=end, verified=True, url="https://example.org/test")


class SelectionTests(unittest.TestCase):
    def setUp(self):
        self.checks = {}
        self.req = dict(date="2026-12-30", sign="aries", checks=self.checks, history=[])
        self.fail = dict(failure="no eligible page after retry")

    def exhausted(self):
        for scope in ("daily", "weekly"):
            for author in DATA["published_rankings"][scope+"_colors"]:
                self.checks[scope+"/"+author] = self.fail

    def test_day_of_replaces_weekly_preview(self):
        self.exhausted()
        self.req["preview"] = True
        self.checks["weekly/shiitake"] = sample("weekly", "蓝色")
        preview = select(self.req)
        self.assertTrue(preview["preview"])
        self.assertEqual(preview["scope"], "weekly")
        self.req.update(history=[preview], preview=False)
        day = self.req["date"]
        self.checks["daily/xiaomeng"] = sample("daily", "橙色", day, day)
        result = select(self.req)
        self.assertFalse(result["preview"])
        self.assertEqual((result["scope"],result["display_color"]), ("daily","橙色"))

    def test_tomorrow_does_not_displace_today(self):
        day = self.req["date"]
        self.req["history"] = [dict(date="2026-12-31", sign="aries", scope="daily",
                                    family="橙色", preview=True)]
        self.checks["daily/xiaomeng"] = sample("daily", "橙色", day, day)
        self.assertEqual(select(self.req)["display_color"], "橙色")

    def test_do_not_skip_unchecked(self):
        self.checks["daily/mitaki"] = sample("daily","红",self.req["date"],self.req["date"])
        self.assertEqual(select(self.req)["next_check"], "daily/xiaomeng")
        self.checks["daily/xiaomeng"] = sample("daily","绿","2026-12-29","2026-12-29")
        self.assertEqual(select(self.req)["author"], "mitaki")

    def test_seven_days_with_sufficient_colors(self):
        self.exhausted()
        for author, color in zip(DATA["published_rankings"]["weekly_colors"],"蓝红橙绿黄"):
            self.checks["weekly/"+author] = sample("weekly",color)
        for i in range(7):
            day = (date(2026,12,28)+timedelta(days=i)).isoformat()
            self.req["date"] = day
            self.checks["daily/xiaomeng"] = sample("daily","紫",day,day) if i==0 else self.fail
            self.checks["monthly/prem"] = sample("monthly","黑","2027-01-01","2027-01-31")
            self.req["history"].append(select(self.req))
        self.assertEqual(len({r["family"] for r in self.req["history"]}),7)
        self.assertEqual(self.req["history"][-1]["scope"],"monthly")

    def test_repeated_family_and_wrong_scope(self):
        self.exhausted()
        self.req["history"] = [dict(date="2026-12-29",sign="aries",family="红",scope="daily")]
        self.checks["daily/xiaomeng"] = dict(sample("daily","红",self.req["date"],self.req["date"]),color="酒红")
        self.checks["daily/mitaki"] = sample("weekly","蓝")
        self.checks["weekly/xiaomeng"] = sample("weekly","绿")
        self.assertEqual(select(self.req)["color"], "绿")

    def test_no_false_new_color(self):
        self.exhausted()
        self.checks["monthly/prem"] = sample("monthly","灰","2026-08-01","2026-08-31")
        self.assertTrue(select(self.req)["unavailable"])

    def test_rotation_and_previous_author(self):
        self.exhausted()
        self.checks["weekly/xiaomeng"] = sample("weekly","绿")
        self.checks["weekly/prem"] = sample("weekly","蓝")
        self.assertEqual(select(self.req)["author"],"xiaomeng")
        self.req["history"] = [dict(date="2026-12-29",sign="aries",family="黄",scope="weekly",author="xiaomeng")]
        self.assertEqual(select(self.req)["author"],"prem")

    def test_one_display_color_without_changing_evidence(self):
        day = self.req["date"]
        for raw, family, expected in [("酒红色","红色","深红色"), ("浅紫色","紫色","浅紫色"),
                                      ("玫瑰色","粉色","粉色"), ("亮红色","红色","红色"),
                                      ("ネイビー","蓝色","深蓝色"), ("薄紅色","粉色","浅粉色")]:
            self.checks["daily/xiaomeng"] = dict(sample("daily",family,day,day),color=raw)
            for style in ("男装","女装","不限"):
                result = select(dict(self.req,style=style))
                self.assertEqual((result["display_color"],result["color"],result["family"]),
                                 (expected,raw,family))
