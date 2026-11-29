#!/usr/bin/env python3
"""The price robot (.github/workflows/geo-rulers-prices.yml) reads a file
from the internet and commits to main, which GitHub Pages publishes. These
checks keep its door shut: every outside action pinned to a commit, no token
left in .git/config, only the publishing job may write, and nothing from
${{ }} pasted into a shell script (an expression there becomes code).

Plain text, no YAML library: python3 -I -B _tools/test/test_price_workflow_is_locked_down.py
"""
import os
import re
import unittest

SITE = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
WORKFLOW = os.path.join(SITE, '.github', 'workflows', 'geo-rulers-prices.yml')
DEPENDABOT = os.path.join(SITE, '.github', 'dependabot.yml')


def lines_of(path):
    with open(path, encoding='utf-8') as f:
        return f.read().split('\n')


def indent(line):
    return len(line) - len(line.lstrip(' '))


def block(lines, i):
    """The lines under line i that are indented deeper than it."""
    out = []
    for line in lines[i + 1:]:
        if line.strip() and indent(line) <= indent(lines[i]):
            break
        out.append(line)
    return out


def jobs(lines):
    """{job name: its lines}."""
    start = next(i for i, l in enumerate(lines) if l.rstrip() == 'jobs:')
    found, name = {}, None
    for line in lines[start + 1:]:
        m = re.match(r'^  ([A-Za-z0-9_-]+):\s*$', line)
        if m:
            name = m.group(1)
            found[name] = []
        elif name and (not line.strip() or indent(line) > 2):
            found[name].append(line)
        elif line.strip() and indent(line) == 0:
            break
    return found


def permissions(lines):
    """{key: value} of the first permissions: block in [lines] (at the
    lowest indentation), or None."""
    level = min((indent(l) for l in lines if l.strip()), default=0)
    for i, line in enumerate(lines):
        if indent(line) == level and re.match(r'^\s*permissions:', line):
            rest = line.split(':', 1)[1].split('#')[0].strip()
            if rest:
                return {'*': rest}
            return dict((k.strip(), v.split('#')[0].strip()) for k, v in
                        (l.split(':', 1) for l in block(lines, i) if l.strip()))
    return None


class PriceWorkflowTest(unittest.TestCase):
    def setUp(self):
        self.lines = lines_of(WORKFLOW)
        self.text = '\n'.join(self.lines)
        self.jobs = jobs(self.lines)

    def test_every_action_is_pinned_to_a_commit(self):
        uses = [l.split('uses:', 1)[1].split('#')[0].strip()
                for l in self.lines if re.match(r'^\s*(- )?uses:', l)]
        self.assertTrue(uses)
        for u in uses:
            self.assertRegex(u, r'^[\w.-]+/[\w./-]+@[0-9a-f]{40}$', u)

    def test_no_checkout_keeps_the_token(self):
        steps = [i for i, l in enumerate(self.lines)
                 if re.match(r'^\s*- uses:\s*actions/checkout@', l)]
        self.assertEqual(len(steps), 2)
        for i in steps:
            body = []
            for line in self.lines[i + 1:]:
                if line.strip().startswith('- ') and indent(line) <= indent(self.lines[i]):
                    break
                if line.strip() and indent(line) < indent(self.lines[i]):
                    break
                body.append(line.strip())
            self.assertIn('persist-credentials: false', body, self.lines[i])

    def test_only_the_publish_job_can_write(self):
        top = permissions([l for l in self.lines[:self.lines.index('jobs:')]])
        self.assertEqual(top, {'contents': 'read'})
        self.assertEqual(set(self.jobs), {'build', 'publish'})
        self.assertEqual(permissions(self.jobs['build']), {'contents': 'read'})
        self.assertEqual(permissions(self.jobs['publish']),
                         {'contents': 'write', 'pages': 'write'})
        build = '\n'.join(self.jobs['build'])
        self.assertNotIn('github.token', build)
        self.assertIsNone(re.search(r'\$\{\{[^}]*secrets\.', self.text))
        self.assertIsNone(re.search(r'(?m)^[^#]*write-all', self.text))
        self.assertIn('needs: build', '\n'.join(self.jobs['publish']))

    def test_no_expression_inside_a_shell_script(self):
        runs = 0
        for i, line in enumerate(self.lines):
            m = re.match(r'^\s*(- )?run:\s*(.*)$', line)
            if not m:
                continue
            runs += 1
            script = [m.group(2)]
            if m.group(2).strip() in ('|', '>', '|-', '>-'):
                script = block(self.lines, i)
            for s in script:
                self.assertNotIn('${{', s, 'line %d' % (i + 1))
        self.assertGreaterEqual(runs, 6)

    def test_the_token_is_given_only_to_the_push_and_the_pages_request(self):
        holders = [i for i, l in enumerate(self.lines) if 'github.token' in l]
        self.assertEqual(len(holders), 2)
        for i in holders:
            step = next(j for j in range(i, -1, -1)
                        if self.lines[j].strip().startswith('- name:'))
            self.assertIn(self.lines[step].split(':', 1)[1].strip(),
                          ('Push to main', 'Ask GitHub Pages to publish'))

    def test_the_publish_job_checks_the_file_again(self):
        publish = '\n'.join(self.jobs['publish'])
        self.assertIn('build_prices.py --check', publish)
        self.assertIn('--against', publish)
        self.assertNotIn('--fetch', publish)
        self.assertNotIn('--xlsx', publish)

    def test_dependabot_watches_the_actions(self):
        text = '\n'.join(lines_of(DEPENDABOT))
        self.assertRegex(text, r'(?m)^version: 2$')
        self.assertRegex(text, r'package-ecosystem: github-actions')
        self.assertRegex(text, r"directory: '/'")
        self.assertRegex(text, r'interval: monthly')


if __name__ == '__main__':
    unittest.main()
