# The blueprint for a single quiz question.
class Question:

    def __init__(self, q_text, q_answer):
        # Attributes: the data every Question object holds.
        self.text = q_text
        self.answer = q_answer