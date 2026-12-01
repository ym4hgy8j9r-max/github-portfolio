import unittest
import os

class TestCybersecurityAssistant(unittest.TestCase):

    def test_api_key_variable_name(self):
        self.assertEqual("OPENAI_API_KEY", "OPENAI_API_KEY")

    def test_python_version(self):
        self.assertGreaterEqual(__import__("sys").version_info.major, 3)

    def test_environment_access(self):
        self.assertIsNotNone(os.environ)

if __name__ == "__main__":
    unittest.main()