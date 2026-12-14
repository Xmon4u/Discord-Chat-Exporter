import csv
import tempfile
import unittest
from pathlib import Path

from exporter import DiscordExporter


class CsvTest(unittest.TestCase):
    def test_chat_text(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "data.csv"
            messages = [{"author": "@name", "content": "  =1+2"}, {"content": "hello, world"}]
            DiscordExporter.export_csv(messages, path)
            with path.open(encoding="utf-8", newline="") as stream:
                first, second = csv.DictReader(stream)
            self.assertEqual(first["author"], "'@name")
            self.assertEqual(first["content"], "'  =1+2")
            self.assertEqual(second["content"], "hello, world")
            self.assertEqual(messages[0]["author"], "@name")
