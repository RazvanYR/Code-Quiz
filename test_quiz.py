import unittest

from codequiz.quiz import QUESTIONS, calculate_score, grade_answer


class QuizTests(unittest.TestCase):
    def test_grade_answer_ignores_case_and_whitespace(self):
        self.assertTrue(grade_answer(" b ", "B"))

    def test_grade_answer_rejects_wrong_answer(self):
        self.assertFalse(grade_answer("A", "B"))

    def test_calculate_score_all_correct(self):
        answers = [question["answer"] for question in QUESTIONS]
        self.assertEqual(calculate_score(answers), len(QUESTIONS))

    def test_calculate_score_mixed_answers(self):
        answers = [question["answer"] for question in QUESTIONS]
        answers[0] = "Z"
        self.assertEqual(calculate_score(answers), len(QUESTIONS) - 1)

    def test_calculate_score_empty_answers(self):
        self.assertEqual(calculate_score([]), 0)


if __name__ == "__main__":
    unittest.main()
