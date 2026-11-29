import importlib.util
from pathlib import Path
import tempfile
import unittest

MODULE = Path(__file__).resolve().parents[1] / 'scripts/check-http-health.py'
spec = importlib.util.spec_from_file_location('health', MODULE)
health = importlib.util.module_from_spec(spec)
spec.loader.exec_module(health)

class EnvTests(unittest.TestCase):
    def test_missing_env(self):
        self.assertEqual(health.read_env(Path('/nonexistent-madmallard-test-env')), {})

    def test_values_and_comments(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / '.env'
            path.write_text('# comment\nMATOMO_PORT=8088\nN8N_PORT="5678"\n')
            self.assertEqual(health.read_env(path), {'MATOMO_PORT': '8088', 'N8N_PORT': '5678'})

class StatusTests(unittest.TestCase):
    def test_dedicated_health_endpoints(self):
        for name in ('metabase', 'n8n'):
            self.assertTrue(health.healthy_status(name, 200))
            for status in (302, 401, 403, 404, 503):
                self.assertFalse(health.healthy_status(name, status))

    def test_browser_endpoints(self):
        for name in ('matomo', 'chatwoot', 'horilla'):
            for status in (200, 302, 401, 403):
                self.assertTrue(health.healthy_status(name, status))
            for status in (404, 429, 500):
                self.assertFalse(health.healthy_status(name, status))

    def test_no_redirect(self):
        self.assertIsNone(health.NoRedirect().redirect_request(
            None, None, 302, '', {}, 'https://example.com'))


if __name__ == '__main__':
    unittest.main()
