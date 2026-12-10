import json
import unittest


class TestQuizData(unittest.TestCase):

    def setUp(self):
        with open("quiz_data.json", "r", encoding="utf-8") as file:
            self.questions = json.load(file)

    def test_questions_exist(self):
        self.assertGreater(len(self.questions), 0)

    def test_required_fields_exist(self):
        for question in self.questions:
            self.assertIn("pashto", question)
            self.assertIn("urdu", question)
            self.assertIn("options", question)
            self.assertIn("options_pashto", question)
            self.assertIn("difficulty", question)

    def test_correct_answers_are_options(self):
        for question in self.questions:
            self.assertIn(question["urdu"], question["options"])
            self.assertIn(question["pashto"], question["options_pashto"])

    def test_difficulty_is_valid(self):
        for question in self.questions:
            self.assertIn(
                question["difficulty"],
                ["Easy", "Medium", "Hard"]
            )


if __name__ == "__main__":
    unittest.main()