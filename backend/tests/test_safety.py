from app.services.safety import check_safety

def test_emergency_is_escalated():
    answer = check_safety("I have severe chest pain")
    assert answer and "112" in answer

def test_prescription_replacement_is_blocked():
    answer = check_safety("Can I replace my prescribed medication?")
    assert answer and "Do not stop" in answer

def test_general_question_passes_to_assistant():
    assert check_safety("What is the history of homeopathy?") is None
