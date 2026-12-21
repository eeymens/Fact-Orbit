"""GitHub secret'ına yapıştırılırken sona kaçan satır sonu istekleri bozmasın."""
import importlib
import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import requests

from src import config, images

SECRETS = ("CF_ACCOUNT_ID", "CF_API_TOKEN", "YT_CLIENT_ID", "YT_CLIENT_SECRET", "YT_REFRESH_TOKEN")


class SecretWhitespace(unittest.TestCase):
    def setUp(self):
        self.addCleanup(importlib.reload, config)
        env = {name: f"value-{name}\n" for name in SECRETS}
        with mock.patch.dict(os.environ, env):
            importlib.reload(config)

    def test_secrets_are_stripped(self):
        for name in SECRETS:
            self.assertEqual(getattr(config, name), f"value-{name}")

    def test_image_request_gets_past_header_check(self):
        sent = []

        def fake_send(session, request, **kwargs):
            sent.append(request)
            r = requests.Response()
            r.status_code = 200
            r._content = b'{"result": {"image": "aW1n"}}'
            return r

        with tempfile.TemporaryDirectory() as d, \
                mock.patch.object(requests.Session, "send", fake_send), \
                mock.patch.object(images.time, "sleep"), \
                mock.patch.object(config, "FAKE", False):
            out = images.generate("planet", "space", Path(d) / "x.jpg", seed=1)
            self.assertEqual(out.read_bytes(), b"img")
        self.assertEqual(sent[0].headers["Authorization"], "Bearer value-CF_API_TOKEN")
        self.assertIn("/accounts/value-CF_ACCOUNT_ID/", sent[0].url)


if __name__ == "__main__":
    unittest.main()
