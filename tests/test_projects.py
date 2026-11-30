from resumeround.projects import find_projects

RESUME = """SKILLS
Python, SQL

PROJECTS
Campus Event Planner (Python, FastAPI, React)
• Built a REST API used by 400 students.
• Added tests and CI.
Bus Delay Predictor | scikit-learn
• Trained a model on timetable data.
Tech stack: Python, pandas

EXPERIENCE
Software Intern - Sample Tech
• Fixed bugs.
"""


def test_finds_titles_without_the_tech_stack():
    assert find_projects(RESUME) == ["Campus Event Planner", "Bus Delay Predictor"]


def test_stops_at_the_next_heading():
    assert "Software Intern - Sample Tech" not in find_projects(RESUME)


def test_returns_nothing_without_a_projects_section():
    assert find_projects("SKILLS\nPython\n\nEXPERIENCE\nIntern") == []


def test_limits_the_number_of_projects():
    lines = "\n".join(f"Project Number {n}\n• Did a thing." for n in range(10))
    assert len(find_projects("PROJECTS\n" + lines)) == 4
