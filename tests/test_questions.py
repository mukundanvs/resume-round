from resumeround.questions import (
    behavioural_questions,
    generate_questions,
    project_questions,
    technical_questions,
)

RESUME = """PROJECTS
Campus Event Planner (Python, FastAPI)
• Built a REST API.

SKILLS
Python, SQL, Terraform
"""


def test_project_questions_name_the_project():
    questions = project_questions(RESUME)
    assert len(questions) == 2
    assert all("Campus Event Planner" in q.text for q in questions)
    assert all(q.category == "project" for q in questions)


def test_technical_questions_follow_the_skills():
    texts = " ".join(q.text for q in technical_questions(RESUME))
    assert "list, a tuple and a set" in texts
    assert "INNER JOIN" in texts


def test_skill_outside_the_vocabulary_adds_no_technical_question():
    assert technical_questions("Skills: Terraform") == []


def test_skill_without_bank_entry_gets_a_generic_question():
    texts = [q.text for q in technical_questions("Skills: Flask")]
    assert texts == [
        "You list Flask. Describe a task where you used it and one problem you ran into."
    ]


def test_technical_questions_respect_the_limit():
    text = "Python SQL Docker Git React Java FastAPI"
    assert len(technical_questions(text, limit=4)) == 4


def test_every_skill_gets_a_question_before_any_gets_a_second():
    texts = [q.text for q in technical_questions("Python SQL Docker", limit=3)]
    assert len(texts) == 3
    assert len(set(texts)) == 3
    assert "list, a tuple and a set" in texts[0]
    assert "INNER JOIN" in texts[1]
    assert "image and a container" in texts[2]


def test_behavioural_questions_are_always_included():
    assert len(behavioural_questions()) == 3
    assert {q.category for q in generate_questions("nothing useful here")} == {"behavioural"}


def test_every_question_explains_a_good_answer():
    for question in generate_questions(RESUME):
        assert question.good_answer


def test_questions_are_grouped_project_technical_behavioural():
    categories = [q.category for q in generate_questions(RESUME)]
    assert categories == sorted(categories, key=["project", "technical", "behavioural"].index)
