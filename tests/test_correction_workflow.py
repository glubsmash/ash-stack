import concurrent.futures
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

TOOL = Path(__file__).resolve().parents[1] / 'plugins/ash-stack/tools/ash_stack.py'
EVENT = dict(work_item='issue-42', type='assumption', source='user',
             assumption='round positions', requirement='allow halves', failure='rounded',
             resolution='preserve precision', status='resolved', evidence='issue-42')


class Workflow(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        subprocess.run(['git', 'init', '-q', str(self.root)], check=True)

    def tearDown(self):
        self.tmp.cleanup()

    def run_tool(self, *args, data=None, expected=0):
        result = subprocess.run([sys.executable, str(TOOL), *args], cwd=self.root,
                                input=json.dumps(data) if data else None, text=True, capture_output=True)
        self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
        return result

    def test_capture_review_and_check(self):
        with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
            results = list(pool.map(lambda _: self.run_tool('capture', data=EVENT), range(16)))
        paths = [Path(r.stdout.strip()) for r in results]
        self.assertEqual(len(set(paths)), 16)
        self.assertTrue(all(p.exists() for p in paths))
        self.assertEqual(len(self.run_tool('list', 'issue-42').stdout.splitlines()), 16)
        self.assertEqual(self.run_tool('list', 'issue-43').stdout, '')
        self.assertFalse((self.root / '.ash-stack').exists())
        reviewed = dict(EVENT, reviewed_by='reviewer', evidence='public criterion')
        (self.root / 'reviewed.json').write_text(json.dumps(reviewed))
        published = self.run_tool('publish', 'reviewed.json').stdout.strip()
        self.assertEqual(json.loads((self.root / published).read_text())['evidence'], 'public criterion')
        (self.root / 'src').mkdir()
        (self.root / 'fixtures').mkdir()
        (self.root / '.ash-stack/guardrails.json').write_text(json.dumps({'version': 1, 'checks': [{
            'id': 'placement', 'mechanism': 'forbid-literal@1', 'literal': 'round_coordinate(',
            'paths': ['src/*.py'], 'broken_fixture': 'fixtures/broken.txt', 'valid_fixture': 'fixtures/valid.txt'}]}))
        (self.root / 'fixtures/broken.txt').write_text('round_coordinate(x)')
        (self.root / 'fixtures/valid.txt').write_text('place(x)')
        (self.root / 'src/placement.py').write_text('round_coordinate(x)')
        self.assertIn('forbidden literal', self.run_tool('check', expected=1).stderr)
        (self.root / 'src/placement.py').write_text('place(x)')
        self.run_tool('check')
        (self.root / 'fixtures/broken.txt').write_text('place(x)')
        self.assertIn('fixture proof failed', self.run_tool('check', expected=1).stderr)


if __name__ == '__main__':
    unittest.main()
