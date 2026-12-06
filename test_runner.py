import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from openstudy.runner import load_exercise, run_submission

class RunnerTests(unittest.TestCase):
    def test_correct_solution_result(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / "solution.py"
            source.write_text("print(input())", encoding="utf-8")
            completed = subprocess.CompletedProcess(args=["python"], returncode=0, stdout="hi\\n", stderr="")
            exercise = {"cases": [{"input": "hi\\n", "expected": "hi\\n"}]}
            with patch("openstudy.runner.subprocess.run", return_value=completed):
                self.assertTrue(run_submission(source, exercise)[0]["passed"])

    def test_wrong_output_result(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / "solution.py"
            source.write_text("print('wrong')", encoding="utf-8")
            completed = subprocess.CompletedProcess(args=["python"], returncode=0, stdout="wrong\\n", stderr="")
            exercise = {"cases": [{"input": "hi\\n", "expected": "hi\\n"}]}
            with patch("openstudy.runner.subprocess.run", return_value=completed):
                self.assertFalse(run_submission(source, exercise)[0]["passed"])

    def test_timeout_result(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / "solution.py"
            source.write_text("while True: pass", encoding="utf-8")
            exercise = {"cases": [{"input": "", "expected": ""}]}
            with patch("openstudy.runner.subprocess.run", side_effect=subprocess.TimeoutExpired("python", 2)):
                self.assertFalse(run_submission(source, exercise)[0]["passed"])

    def test_load_json(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "exercise.json"
            path.write_text('{"cases":[{"input":"a","expected":"b"}]}', encoding="utf-8")
            self.assertEqual(len(load_exercise(path)["cases"]), 1)

if __name__ == "__main__":
    unittest.main()
