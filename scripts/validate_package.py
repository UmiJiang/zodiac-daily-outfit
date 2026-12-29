#!/usr/bin/env python3
"""Offline package checks, requiring only Python 3.9+. Not a live runtime test."""
import json
import re
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
def validate(root):
    errors = []
    text = (root/'SKILL.md').read_text()
    front = re.match(r'\A---\n(.*?)\n---\n', text, re.S)
    fields = dict(re.findall(r'^(name|description):\s*(.+)$', front.group(1), re.M)) if front else {}
    name = fields.get('name','')
    if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*',name) or len(name)>64 or name!=root.name:
        errors.append('Invalid name or folder mismatch')
    if not 1<=len(fields.get('description',''))<=1024:
        errors.append('Invalid description/frontmatter')
    for file in root.rglob('*'):
        if not file.is_file() or file.suffix not in ('.md','.json','.yaml','.yml') or '.git' in file.parts:
            continue
        text=file.read_text()
        if re.search(r'/Users/|/var/folders/|/private/var/|file://',text):
            errors.append('Private path: '+str(file.relative_to(root)))
        if file.suffix=='.md':
            for link in re.findall(r'\]\(([^)]+)\)',text):
                link=link.strip('<>').split('#')[0]
                if not link or re.match(r'[a-zA-Z][a-zA-Z0-9+.-]*:',link):continue
                target=(file.parent/link).resolve()
                if not target.is_relative_to(root.resolve()) or not target.exists():errors.append('Broken/outside link: '+link)
    try:
        data=json.loads((root/'references/source-candidates.json').read_text())
        ids=[c['id'] for c in data['candidates']]
        lookup={c['id']:c for c in data['candidates']}
        if len(ids)!=len(set(ids)):errors.append('Duplicate candidate ID')
        ranks=data["published_rankings"]
        if ranks.get("fortune") != {"daily":["annie","twins","mitaki","yasmin"],"weekly":["twins","shiitake"]}:
            errors.append("Invalid fortune order")
        if data.get("monthly_fallback") != ["prem"] or not lookup["prem"].get("monthly_channels") or lookup["prem"].get("monthly_color") != "verified":
            errors.append("Invalid monthly fallback")
        for key,cap in [('daily_colors','daily_color'),('weekly_colors','weekly_color')]:
            rank=data['published_rankings'][key]
            if rank is None:
                errors.append('Unpublished ranking: '+key);continue
            if not isinstance(rank,list) or not rank or len(rank)!=len(set(rank)):
                errors.append('Invalid ranking: '+key);continue
            if set(rank)!=set(data["tiers"][key]):errors.append("Ranking tier mismatch")
            expected=[]
            for sid in rank:
                item=lookup.get(sid,{})
                f=item.get('followers',{})
                count=f.get('count')
                if type(count) is not int or count<0 or not all(f.get(k) for k in ['platform','account','evidence_url','observed_at']):
                    errors.append('Missing follower evidence: '+sid);continue
                if item.get(cap)!='verified':errors.append('Unverified color capability: '+sid)
                if key=='daily_colors' and item.get('color_scope')=='weekly_theme_only':errors.append('Weekly theme used as daily color: '+sid)
                channel_key='daily_channels' if key=='daily_colors' else 'weekly_channels'
                if not item.get(channel_key):errors.append('Missing runtime channels: '+sid)
                expected.append(((*data["tiers"][key].get(sid,[99,99]),-count,sid),sid))
            if len(expected)==len(rank) and [sid for _,sid in sorted(expected)]!=rank:errors.append('Wrong ranking order: '+key)
    except (ValueError,KeyError,TypeError,OSError) as exc:errors.append('Invalid source data: '+str(exc))
    return errors
if __name__=='__main__':
    errors=validate(ROOT)
    for error in errors:print('FAIL:',error)
    if not errors:
        print('PASS: structure, local links, private paths, ranking metadata')
        print('Published subset rankings validated. Independent live/cross-agent compatibility not tested.')
    sys.exit(bool(errors))
