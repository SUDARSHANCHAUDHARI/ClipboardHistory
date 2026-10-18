#!/usr/bin/env python3
"""Tests for the clipboard secret filter. Run: python3 -m unittest test_clip_history.py"""
import unittest

from clip_history import SECRET

# Fake tokens are assembled at runtime so secret scanners don't flag this file.
X = "A1b2C3d4E5f6G7h8I9j0K1l2"
LIKELY_SECRETS = {
    "aws access key": "AKIA" + "ABCDEFGHIJKLMNOP",
    "aws temp key": "ASIA" + "ABCDEFGHIJKLMNOP",
    "github classic": "ghp" + "_" + X,
    "github oauth": "gho" + "_" + X,
    "github fine-grained": "github" + "_pat_" + "11ABC_" + X,
    "openai style": "sk" + "-" + X,
    "stripe live": "sk" + "_live_" + X,
    "stripe test": "sk" + "_test_" + X,
    "stripe restricted": "rk" + "_live_" + X,
    "slack bot": "xox" + "b-1234567890-" + X,
    "slack user": "xox" + "p-1234567890-" + X,
    "jwt": "ey" + "JhbGciOiJIUzI1NiJ9.eyJzdWIiOiIxMjM0NTY3ODkwIn0.dozjgNryP4J3jVmNHl0w5N_XgL0n3I9PlFUP0THsR8U",
    "private key": "-----BEGIN " + "OPENSSH PRIVATE KEY-----",
    "google api key": "AI" + "za" + X,
}
PLAIN = [
    "hello world",
    "https://example.com/path?q=1",
    "git commit -m 'fix: thing'",
    "skeleton_live_view",
    "file.name.txt",
]


class SecretFilterTest(unittest.TestCase):
    def test_blocks_likely_secrets(self):
        for name, value in LIKELY_SECRETS.items():
            with self.subTest(name):
                self.assertIsNotNone(SECRET.search(f"token: {value} "), name)

    def test_keeps_plain_text(self):
        for text in PLAIN:
            with self.subTest(text):
                self.assertIsNone(SECRET.search(text), text)


if __name__ == "__main__":
    unittest.main()
