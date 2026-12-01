"""Regression checks for faults that would make a published package misleading."""
import json
import shutil
import tempfile
import unittest
from pathlib import Path
from validate_package import ROOT, validate

class PackageTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.root=Path(self.temp.name)/ROOT.name
        shutil.copytree(ROOT,self.root,ignore=shutil.ignore_patterns('__pycache__','.git'))
    def tearDown(self):self.temp.cleanup()
    def test_candidate_passes(self):self.assertEqual(validate(self.root),[])
    def test_missing_reference_fails(self):
        (self.root/'references/colors.md').unlink()
        self.assertTrue(any('Broken' in e for e in validate(self.root)))
    def test_machine_path_fails(self):
        (self.root/'docs/leak.md').write_text('/'+'Users/example/private-note.md')
        self.assertTrue(any('Private path' in e for e in validate(self.root)))
    def test_unverified_ranking_fails(self):
        file=self.root/'references/source-candidates.json'
        data=json.loads(file.read_text());data['published_rankings']['daily_colors']=[data['candidates'][0]['id']]
        file.write_text(json.dumps(data))
        self.assertTrue(any('follower evidence' in e for e in validate(self.root)))
    def test_null_ranking_fails(self):
        file=self.root/'references/source-candidates.json'
        data=json.loads(file.read_text());data['published_rankings']['daily_colors']=None
        file.write_text(json.dumps(data))
        self.assertTrue(any('Unpublished ranking' in e for e in validate(self.root)))
    def test_reversed_verified_ranking_fails(self):
        file=self.root/'references/source-candidates.json';data=json.loads(file.read_text())
        selected=data['candidates'][:2]
        for c,count in zip(selected,[200,100]):
            c['daily_color']='verified';c['followers']={'count':count,'platform':'fixture','account':'fixture','evidence_url':'https://example.org/fixture','observed_at':'2026-11-30'}
        data['published_rankings']['daily_colors']=[c['id'] for c in reversed(selected)]
        file.write_text(json.dumps(data))
        self.assertTrue(any('Wrong ranking' in e for e in validate(self.root)))
    def test_weekly_theme_cannot_be_promoted_to_daily(self):
        file=self.root/'references/source-candidates.json';data=json.loads(file.read_text())
        item=next(c for c in data['candidates'] if c['id']=='susyn')
        item['daily_color']='verified';item['daily_channels']=item['weekly_channels']
        data['published_rankings']['daily_colors']=['susyn']
        file.write_text(json.dumps(data))
        self.assertTrue(any('Weekly theme used as daily' in e for e in validate(self.root)))
    def test_ranked_source_requires_runtime_channels(self):
        file=self.root/'references/source-candidates.json';data=json.loads(file.read_text())
        item=next(c for c in data['candidates'] if c['id']=='xiaomeng')
        item['daily_channels']=[]
        file.write_text(json.dumps(data))
        self.assertTrue(any('Missing runtime channels' in e for e in validate(self.root)))
if __name__=='__main__':unittest.main()
