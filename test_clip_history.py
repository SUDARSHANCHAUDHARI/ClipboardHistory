#!/usr/bin/env python3
"""Tests for the clipboard secret filter and stable copy ids. Run: python3 -m unittest test_clip_history.py"""
import sys
import unittest
from unittest import mock

import clip_history
from clip_history import SECRET, key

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


class ConcealedTypeTest(unittest.TestCase):
    def poll_with(self, types):
        with mock.patch.object(clip_history, "pbpaste", return_value="Xk9#vQ2!mP"), \
             mock.patch.object(clip_history, "pb_types", return_value=types), \
             mock.patch.object(clip_history, "load", return_value=[]), \
             mock.patch.object(clip_history, "save") as save:
            clip_history.poll()
        return save

    def test_skips_password_manager_copies(self):
        for t in clip_history.SKIP_TYPES:
            with self.subTest(t):
                self.poll_with({"public.utf8-plain-text", t}).assert_not_called()

    def test_saves_ordinary_copies(self):
        self.poll_with({"public.utf8-plain-text"}).assert_called_once_with(["Xk9#vQ2!mP"])


class CopyByIdTest(unittest.TestCase):
    def run_copy(self, history, entry_id):
        with mock.patch.object(clip_history, "load", return_value=history), \
             mock.patch.object(sys, "argv", ["clip_history.py", "copy", entry_id]):
            clip_history.main()

    @mock.patch.object(clip_history, "pbcopy")
    def test_copies_same_entry_after_history_shifts(self, pbcopy):
        drawn = ["c", "b", "a"]
        entry_id = key(drawn[2])  # menu drawn, user clicks "a"
        shifted = ["new", "c", "b", "a"]  # a poll inserted at index 0 before the click
        self.run_copy(shifted, entry_id)
        pbcopy.assert_called_once_with("a")

    @mock.patch.object(clip_history, "pbcopy")
    def test_unknown_id_exits_nonzero_without_copying(self, pbcopy):
        with self.assertRaises(SystemExit) as ctx:
            self.run_copy(["a"], key("gone"))
        self.assertNotEqual(ctx.exception.code, 0)
        pbcopy.assert_not_called()


if __name__ == "__main__":
    unittest.main()
