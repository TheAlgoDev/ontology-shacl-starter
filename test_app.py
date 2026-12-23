import unittest

import app


class ExampleTests(unittest.TestCase):
    def test_example(self):
        self.assertTrue(app.validate_sample())
        graph = app.Graph().parse(app.ROOT / "assets.ttl")
        graph.remove((None, app.EX.site, None))
        self.assertFalse(app.check(graph))
        with self.assertRaises(ValueError):
            app.check(app.Graph())
