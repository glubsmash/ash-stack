import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HOOK = ROOT / 'plugins/ash-stack/hooks/oops_hook.py'
TOOL = ROOT / 'plugins/ash-stack/tools/ash_stack.py'


class HookWorkflow(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        subprocess.run(['git', 'init', '-q', str(self.root)], check=True)
        self.config = self.root / '.ash-stack/oops-hooks.json'
        self.event = {'cwd': str(self.root), 'session_id': 'session', 'turn_id': 'turn',
                      'hook_event_name': 'UserPromptSubmit'}

    def tearDown(self):
        self.temp.cleanup()

    def invoke(self, event):
        r = subprocess.run([sys.executable, str(HOOK)], input=json.dumps(event), cwd=self.root,
                           text=True, capture_output=True, check=True)
        return json.loads(r.stdout)

    def enable(self):
        self.config.parent.mkdir(exist_ok=True)
        self.config.write_text(json.dumps({'enabled': True, 'work_item': 'issue-42'}))

    def submit(self, prompt, turn='turn', session='session'):
        return self.invoke({**self.event, 'prompt': prompt, 'turn_id': turn, 'session_id': session})

    def test_opt_in_and_correction_examples(self):
        self.assertEqual(self.submit("That's not what I meant"), {})
        self.enable()
        corrections = ["That's not what I meant; keep the tutorial.",
                       'You misunderstood: I wanted the original colors.',
                       'I meant the other file.', 'I asked you to keep the existing API.',
                       'No, I wanted a draft.', 'You were supposed to run the test.']
        for n, prompt in enumerate(corrections):
            with self.subTest(prompt=prompt):
                result = self.submit(prompt, str(n), str(n))
                self.assertIn('additionalContext', result['hookSpecificOutput'])
        directory = self.root / '.git/ash-stack/candidates'
        self.assertEqual(len(list(directory.glob('*.json'))), len(corrections))
        for path in directory.glob('*.json'):
            data = path.read_text()
            self.assertNotIn('tutorial', data)
            self.assertNotIn('prompt', data)

    def test_ordinary_messages_do_not_create_candidates(self):
        self.enable()
        ordinary = ['Please keep the tutorial.', 'Run the tests again.',
                    'I want to change the requirement to blue.',
                    'The test failed; investigate why.', 'Can you explain this result?']
        for n, prompt in enumerate(ordinary):
            with self.subTest(prompt=prompt):
                self.assertEqual(self.submit(prompt, str(n), str(n)), {})
        self.assertFalse((self.root / '.git/ash-stack/candidates').exists())

    def test_pending_review_and_classification(self):
        self.enable()
        self.submit("That's not what I meant")
        candidates = self.root / '.git/ash-stack/candidates'
        candidate = next(candidates.glob('*.json')).stem
        self.submit("That's not what I meant")
        self.assertEqual(len(list(candidates.glob('*.json'))), 1)
        stop = {**self.event, 'hook_event_name': 'Stop', 'stop_hook_active': False}
        self.assertEqual(self.invoke(stop)['decision'], 'block')
        self.assertEqual(self.invoke({**stop, 'stop_hook_active': True}), {})
        self.assertEqual(self.invoke({**stop, 'session_id': 'other'}), {})
        event = {'work_item': 'issue-42', 'type': 'user_correction', 'source': 'user',
                 'assumption': 'removed tutorial', 'requirement': 'keep tutorial',
                 'failure': 'tutorial removed', 'resolution': 'restored', 'status': 'resolved',
                 'evidence': 'user correction'}
        captured = subprocess.run([sys.executable, str(TOOL), 'capture'], cwd=self.root,
                                  input=json.dumps(event), text=True, capture_output=True, check=True)
        event_id = Path(captured.stdout.strip()).stem
        listed = subprocess.run([sys.executable, str(HOOK), 'list', 'issue-42'], cwd=self.root,
                                capture_output=True, text=True, check=True)
        self.assertEqual(json.loads(listed.stdout)['id'], candidate)
        subprocess.run([sys.executable, str(HOOK), 'resolve', candidate, 'recorded', event_id],
                       cwd=self.root, capture_output=True, text=True, check=True)
        self.assertEqual(self.invoke(stop), {})
        self.assertEqual(json.loads((candidates / 'decisions' / (candidate + '.json')).read_text())['event_id'], event_id)

    def test_packaging_and_work_item_scope(self):
        plugin_root = ROOT / 'plugins/ash-stack'
        self.assertFalse((plugin_root / 'plugin.json').exists())
        manifest = json.loads((plugin_root / '.codex-plugin/plugin.json').read_text())
        hook_file = plugin_root / manifest['hooks']
        hooks = json.loads(hook_file.read_text())['hooks']
        self.assertEqual(set(hooks), {'UserPromptSubmit', 'Stop'})
        self.enable()
        self.submit("I meant the other file")
        candidate = next((self.root / '.git/ash-stack/candidates').glob('*.json')).stem
        event = {'work_item': 'issue-other', 'type': 'user_correction', 'source': 'user',
                 'assumption': 'unknown', 'requirement': 'unknown', 'failure': 'wrong file',
                 'resolution': 'unknown', 'status': 'open', 'evidence': 'user correction'}
        captured = subprocess.run([sys.executable, str(TOOL), 'capture'], cwd=self.root,
                                  input=json.dumps(event), text=True, capture_output=True, check=True)
        event_id = Path(captured.stdout.strip()).stem
        result = subprocess.run([sys.executable, str(HOOK), 'resolve', candidate, 'recorded', event_id],
                                cwd=self.root, capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('different work item', result.stderr)

    def test_false_positive_can_be_dismissed(self):
        self.enable()
        self.submit('The example says "I meant the other file".')
        candidate = next((self.root / '.git/ash-stack/candidates').glob('*.json')).stem
        subprocess.run([sys.executable, str(HOOK), 'resolve', candidate, 'dismissed'],
                       cwd=self.root, capture_output=True, text=True, check=True)
        self.assertEqual(self.submit('Continue', 'next'), {})


if __name__ == '__main__':
    unittest.main()
